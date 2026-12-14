"""Agent B independent check of the LAW-0157 bicubic (one coefficient of f changed, new first shape entry).
Inputs only from proof.md: columns 1 and 4 of f, the 12 orbit coefficients of P.
Full monomial bases over GF(p), p = 1000003 (not A's primes); isotypic projection
by explicit group averaging. Convention-free: ranks reported for every pair of input
characters whose sum is an output character present on X."""
import itertools, numpy as np
p=1000003
assert (p-1)%3==0
w=next(pow(a,(p-1)//3,p) for a in range(2,100) if pow(a,(p-1)//3,p)!=1)
def tern(n): return [(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)]
def mons(a,b): return [x+y for x in tern(a) for y in tern(b)]
def shift(e): return (e[2],e[0],e[1],e[5],e[3],e[4])
def wt(e): return (e[1]+2*e[2]-e[4]-2*e[5])%3
def poly(d):  # dict exponent->coef from {string:coef} with order x0x1x2y0y1y2
    return {tuple(int(c) for c in k):v%p for k,v in d.items()}
def mul(a,b):
    out={}
    for e,x in a.items():
        for f,y in b.items():
            g=tuple(i+j for i,j in zip(e,f)); out[g]=(out.get(g,0)+x*y)%p
    return {k:v for k,v in out.items() if v}
def sh(a): return {shift(e):v for e,v in a.items()}
col1=(poly({'000100':1}),poly({'001020':1,'010002':2,'100011':1}))
col4=(poly({'100000':1}),poly({'110010':1,'101001':1,'011100':1,'002010':2,'020001':2}))  # LAW-0157: x0^2 y0 dropped
cols=[]
for c,bdeg in ((col1,(1,0)),(col4,(0,1))):
    for k in range(3):
        cols.append((c,bdeg)); c=(sh(c[0]),sh(c[1]))
table={'300300':(-1288180*pow(150133,p-2,p))%p,'300111':2,'300030':6,'300003':8,'210210':4,'210102':9,'210021':2,
       '201201':4,'201120':-11,'201012':1,'111300':-9,'111111':-7}
P={}
for r,c in table.items():
    e=tuple(int(x) for x in r)
    for f in {e,shift(e),shift(shift(e))}: P[f]=c%p
assert all(wt(e)==0 for e in P)
# ---- spaces
Cdeg=[(1,1),(2,2)]
Cb=[(i,m) for i,d in enumerate(Cdeg) for m in mons(*d)]; Ci={t:n for n,t in enumerate(Cb)}
S2=[((0,0),(2,2)),((0,1),(3,3)),((1,1),(4,4))]
Sb=[(s,m) for s,(lab,d) in enumerate(S2) for m in mons(*d)]; Si={t:n for n,t in enumerate(Sb)}
def rank(M):
    M=np.array(M,dtype=np.int64)%p; r=0; rows,cols_=M.shape
    for c in range(cols_):
        piv=next((i for i in range(r,rows) if M[i,c]),None)
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; M[r]=M[r]*pow(int(M[r,c]),p-2,p)%p
        nz=np.nonzero(M[:,c])[0]
        for i in nz:
            if i!=r: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
        if r==rows: break
    return r
def nullspace_left(R,n):  # functionals phi on F_p^n with phi(R rows)=0
    M=np.array(R,dtype=np.int64)%p; rows=M.shape[0]; r=0; pivs=[]
    for c in range(n):
        piv=next((i for i in range(r,rows) if M[i,c]),None)
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; M[r]=M[r]*pow(int(M[r,c]),p-2,p)%p
        for i in np.nonzero(M[:,c])[0]:
            if i!=r: M[i]=(M[i]-M[i,c]*M[r])%p
        pivs.append(c); r+=1
    free=[c for c in range(n) if c not in pivs]
    # functional: annihilates rowspace -> rowspace has basis M[:r]; phi with phi.M[i]=0
    # complement coordinates: phi defined on free coords, phi on pivots determined
    out=[]
    for f in free:
        phi=np.zeros(n,dtype=np.int64); phi[f]=1
        for i,c in enumerate(pivs): phi[c]=(-M[i,f])%p
        out.append(phi)
    return out,r
# ---- H1(V) relations: f(H0(B))
I1=[]
for (c,bdeg) in cols:
    for s in mons(*bdeg):
        v=np.zeros(len(Cb),dtype=np.int64)
        for i in (0,1):
            for e,x in mul(c[i],{s:1}).items(): v[Ci[(i,e)]]=(v[Ci[(i,e)]]+x)%p
        I1.append(v)
print('h0(C)=',len(Cb),' rank f(H0(B))=',rank(I1),' => h1(V)=',len(Cb)-rank(I1))
# ---- group action on C and S2C basis (natural linearization)
def act_vec(v,basis,index,g):
    a,b=g; out=np.zeros_like(v)
    for n,x in enumerate(v):
        if not x: continue
        s,e=basis[n]
        f=e
        for _ in range(a): f=shift(f)
        ph=pow(w,(b*wt(e))%3,p)
        out[index[(s,f)]]=(out[index[(s,f)]]+x*ph)%p
    return out
G=list(itertools.product(range(3),repeat=2))
inv=rank(I1+[act_vec(v,Cb,Ci,g) for v in I1 for g in G])
print('f(H0(B)) invariant under Z3xZ3:',inv==rank(I1))
# isotypic projector: monomial orbit sums with characters
def proj(v,basis,index,chi):
    out=np.zeros_like(v)
    for g in G:
        c=pow(w,(-(chi[0]*g[0]+chi[1]*g[1]))%3,p)
        out=(out+c*act_vec(v,basis,index,g))%p
    return out*pow(9,p-2,p)%p
def isotypic_basis(basis,index,chi):
    vs=[]
    for n in range(len(basis)):
        e=np.zeros(len(basis),dtype=np.int64); e[n]=1
        vs.append(proj(e,basis,index,chi))
    # independent subset
    B=[]; 
    for v in vs:
        if v.any() and rank(B+[v])>len(B): B.append(v)
    return B
fam={}
for chi in G:
    Ichi=[proj(v,Cb,Ci,chi) for v in I1]; Ichi=[v for v in Ichi if v.any()]
    r0=rank(Ichi) if Ichi else 0
    reps=[]
    for v in isotypic_basis(Cb,Ci,chi):
        if rank(Ichi+reps+[v])>r0+len(reps): reps.append(v)
    fam[chi]=reps
print('H1(V) character multiplicities:',{''.join(map(str,c)):len(v) for c,v in fam.items()})
# ---- H2(W) quotient on X: S2C / (f.H0(B(x)C) + P-multiples)
R=[]
for (c,bdeg) in cols:
    for ci,cd in enumerate(Cdeg):
        for s in mons(bdeg[0]+cd[0],bdeg[1]+cd[1]):
            v=np.zeros(len(Sb),dtype=np.int64)
            for j in (0,1):
                lab=tuple(sorted((j,ci))); sidx=[l for l,_ in S2].index(lab)
                for e,x in mul(c[j],{s:1}).items(): v[Si[(sidx,e)]]=(v[Si[(sidx,e)]]+x)%p
            R.append(v)
nf=rank(R)
for sidx,shift_deg in ((1,(0,0)),(2,(1,1))):
    for m in mons(*shift_deg):
        v=np.zeros(len(Sb),dtype=np.int64)
        for e,x in mul(P,{m:1}).items(): v[Si[(sidx,e)]]=x
        R.append(v)
phis,rR=nullspace_left(R,len(Sb))
print('h0(S2C)=',len(Sb),' rank f-part=',nf,' rank with P=',rR,' => h2(W) on X =',len(phis))
inv2=rank(R+[act_vec(v,Sb,Si,g) for v in R[:60] for g in G[1:]])==rR
print('relation space invariant (sampled):',inv2)
def sym(u,v):  # (u1,u2).(v1,v2) -> S2C
    def part(vec,i): return {Cb[n][1]:int(x) for n,x in enumerate(vec) if x and Cb[n][0]==i}
    U=[part(u,0),part(u,1)]; V=[part(v,0),part(v,1)]
    out=np.zeros(len(Sb),dtype=np.int64)
    for (i,j) in ((0,0),(0,1),(1,0),(1,1)):
        lab=tuple(sorted((i,j))); sidx=[l for l,_ in S2].index(lab)
        for e,x in mul(U[i],V[j]).items(): out[Si[(sidx,e)]]=(out[Si[(sidx,e)]]+x)%p
    return out
# output characters present on X
outchars=[]
for chi in G:
    # phi has character chi^-1 if phi.(chi-isotypic) nonzero
    test=[proj(np.eye(len(Sb),dtype=np.int64)[n],Sb,Si,chi) for n in range(0,len(Sb),1)]
    if any(int(np.dot(ph,t)%p) for ph in phis for t in test): outchars.append(chi)
print('characters of H2(W) products that survive on X:',[''.join(map(str,c)) for c in outchars])
ranks={}
for t in outchars:
    for g in G:
        gp=((t[0]-g[0])%3,(t[1]-g[1])%3)
        best=0
        for ph in phis:
            M=[[int(np.dot(ph,sym(u,v))%p) for v in fam[gp]] for u in fam[g]]
            best=max(best,rank(M) if any(any(r) for r in M) else 0)
        ranks[(t,g)]=best
print('rank of every product block g x (t-g) -> t:',sorted(set(ranks.values())),'over',len(ranks),'blocks')
for (t,g),r in sorted(ranks.items()): print(' t=%d%d g=%d%d rank %d'%(t+g+(r,)))

pts=[(1,0,0,1,0,0),(0,1,0,0,1,0),(0,0,1,0,0,1)]
def ev(poly,pt): return sum(c*all(pt[i]>0 or e[i]==0 for i in range(6)) for e,c in poly.items())%p
print('second row of every f column vanishes at the three diagonal points:',all(ev(c[1],pt)==0 for c,_ in cols for pt in pts))
print('P nonzero at those points (X avoids the ambient rank defects):',all(ev(P,pt)!=0 for pt in pts))
# evaluation detector: C1 = O(2,2) component evaluated at p=(e0,e0)
p0=(1,0,0,1,0,0)
def evvec(v): return sum(int(x) for n,x in enumerate(v) if x and Cb[n][0]==1 and all(p0[i]>0 or Cb[n][1][i]==0 for i in range(6)))%p
print('evaluation at p kills all of f(H0(B)):',all(evvec(v)==0 for v in I1))
print('evaluation nonzero on family block (character: number of reps with nonzero value):',{''.join(map(str,c)):sum(evvec(v)!=0 for v in fam[c]) for c in G})
