"""Agent B check of the LAW-0156 'three conditions force four' claim, independent code.
Reuses yuk_b.py definitions (spaces, group action, f-relations)."""
import numpy as np, itertools
src=open('yuk_b.py').read().split('# ---- H2(W) quotient on X')[0]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)
# f-part relations in S2C
Rf=[]
for (c,bdeg) in cols:
    for ci,cd in enumerate(Cdeg):
        for s in mons(bdeg[0]+cd[0],bdeg[1]+cd[1]):
            v=np.zeros(len(Sb),dtype=np.int64)
            for j in (0,1):
                lab=tuple(sorted((j,ci))); sidx=[l for l,_ in S2].index(lab)
                for e,x in mul(c[j],{s:1}).items(): v[Si[(sidx,e)]]=(v[Si[(sidx,e)]]+x)%p
            Rf.append(v)
phis,rf=nullspace_left(Rf,len(Sb))
print('ambient quotient dim (f only):',len(phis))
# 12 invariant (3,3) basis polynomials = orbit sums of weight-0 orbit reps
reps=[]
seen=set()
for e in mons(3,3):
    if wt(e)!=0: continue
    o=frozenset({e,shift(e),shift(shift(e))})
    if o in seen: continue
    seen.add(o); reps.append(o)
print('invariant cubic orbits:',len(reps))
def Pvec(coefs):
    d={}
    for o,c in zip(reps,coefs):
        for e in o: d[e]=c%p
    return d
def h2(Pd):
    R=list(Rf)
    for sidx,deg in ((1,(0,0)),(2,(1,1))):
        for m in mons(*deg):
            v=np.zeros(len(Sb),dtype=np.int64)
            for e,x in mul(Pd,{m:1}).items(): v[Si[(sidx,e)]]=x
            R.append(v)
    return len(Sb)-rank(R)
# linear forms: for each nontrivial chi, functional phi_chi on chi-isotypic part, U_chi bilinear of char chi
def iso(vec,chi): return proj(vec,Sb,Si,chi)
L={}
for chi in G:
    if chi==(0,0): continue
    # functional restricted to chi part: phi o proj_chi, pick nonzero one
    fs=[]
    for ph in phis:
        # compute phi on chi-isotypic by applying to projected basis vectors lazily
        fs.append(ph)
    # bilinear of char chi in C1 (deg (1,1)) as polynomial dict
    Ub=[e for e in mons(1,1)]
    Uchi=None
    for e in Ub:
        v=np.zeros(len(Cb),dtype=np.int64); v[Ci[(0,e)]]=1
        pv=proj(v,Cb,Ci,chi)
        if pv.any(): Uchi={Cb[n][1]:int(x) for n,x in enumerate(pv) if x}; break
    rows=[]
    for o in reps:
        Pd={e:1 for e in o}
        v=np.zeros(len(Sb),dtype=np.int64)
        for e,x in mul(Pd,Uchi).items(): v[Si[(2,e)]]=x
        rows.append([int(np.dot(ph,v)%p) for ph in phis])
    # collapse: the image lies in a 1-dim space of functional values; take combination
    M=np.array(rows,dtype=np.int64)
    # pick the phi column with most nonzero
    col=max(range(M.shape[1]),key=lambda j:np.count_nonzero(M[:,j]))
    assert rank(M.T.tolist())<=1, 'not one-dimensional'
    L[chi]=M[:,col]%p
forms=list(L.values())
print('rank of the 8 linear forms:',rank(forms))
pairs=[((0,1),(0,2)),((1,0),(2,0)),((1,1),(2,2)),((1,2),(2,1))]
for a,b in pairs: print(' chi',a,'and',b,'proportional:',rank([L[a],L[b]])==1)
four=[L[a] for a,_ in pairs]
print('rank of the four pair forms:',rank(four))
for k in range(4):
    print(' three forms omitting pair %d have rank'%k,rank([four[j] for j in range(4) if j!=k]))
# witness P from proof.md table
shape={'300300':-3,'300111':2,'300030':6,'300003':8,'210210':4,'210102':9,'210021':2,'201201':4,'201120':-11,'201012':1,'111300':-9,'111111':-7}
Pw={}
for r,c in shape.items():
    e=tuple(int(x) for x in r)
    for f in {e,shift(e),shift(shift(e))}: Pw[f]=c%p
co=[Pw[next(iter(o))] for o in reps]
print('witness: forms vanish?',{''.join(map(str,a)):int(np.dot(L[a],co)%p)==0 for a,_ in pairs},' h2 =',h2(Pw))
# strata: solve k of the four forms with random other coefficients
rng=np.random.default_rng(156)
def kernel_point(Fs):
    # random solution of Fs.x=0 over GF(p)
    A=[list(f) for f in Fs]
    n=12
    while True:
        x=rng.integers(1,p,n)
        if not Fs: return x
        # adjust last len(Fs) coords by solving
        k=len(Fs); Asub=np.array([[f[j] for j in range(n-k,n)] for f in Fs],dtype=object)
        b=[(-sum(int(f[j])*int(x[j]) for j in range(n-k)))%p for f in Fs]
        # solve Asub y=b mod p via sympy
        from sympy import Matrix
        Ms=Matrix(Asub.tolist())
        try: y=Ms.inv_mod(p)*Matrix(b)
        except Exception: continue
        for i in range(k): x[n-k+i]=int(y[i])%p
        return x
for k in range(0,4):
    for combo in itertools.combinations(range(4),k):
        x=kernel_point([four[j] for j in combo])
        vanish=[int(np.dot(f,x)%p)==0 for f in four]
        print(' impose',combo,'-> forms vanishing',sum(vanish),' h2(X,W) =',h2(Pvec(x)))
        break
