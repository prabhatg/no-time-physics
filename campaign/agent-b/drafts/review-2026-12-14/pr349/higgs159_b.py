"""Agent B independent check of LAW-0159: does the first-three-column shear s change the
light-Higgs count h2(W) on X?  Own transcription of the witness (a=b=1, c=(s,s,s,1,2,1),
d=(0,1,1,1,2,2)) and of the shape w; own linear algebra over GF(1000003)."""
import numpy as np, itertools, random
p=1000003
def tern(n): return [(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)]
def mons(a,b): return [x+y for x in tern(a) for y in tern(b)]
def rot(e,r):  # x_i->x_{i+r}, y_i->y_{i+r}
    x=[0]*3; y=[0]*3
    for i in range(3): x[(i+r)%3]=e[i]; y[(i+r)%3]=e[3+i]
    return tuple(x+y)
def wt(e): return (e[1]+2*e[2]-e[4]-2*e[5])%3
def ex(*idx):  # variable indices 0..2 x, 3..5 y -> exponent
    e=[0]*6
    for i in idx: e[i]+=1
    return tuple(e)
def mul(a,b):
    o={}
    for e,x in a.items():
        for f,y in b.items():
            g=tuple(i+j for i,j in zip(e,f)); o[g]=(o.get(g,0)+x*y)%p
    return {k:v for k,v in o.items() if v}
def columns(s,a=1,b=1,c=(0,0,0,1,2,1),d=(0,1,1,1,2,2)):
    c=[(c[i]+(s if i<3 else 0))%p for i in range(6)]
    S0=[(0,3,3),(1,3,4),(2,3,5),(2,4,4),(1,5,5),(0,4,5)]   # source O(1,0): y0*x.y , ...
    S1=[(0,0,3),(0,1,4),(0,2,5),(1,2,3),(2,2,4),(1,1,5)]   # source O(0,1)
    cols=[]
    for r in range(3):
        cols.append(({rot(ex(3),r):a},{rot(ex(*m),r):v for m,v in zip(S0,c) if v},(1,0)))
    for r in range(3):
        cols.append(({rot(ex(0),r):b},{rot(ex(*m),r):v for m,v in zip(S1,d) if v},(0,1)))
    return cols
# shape: 12 invariant cyclic orbits of weight-0 bicubic monomials, in lexicographic order of
# sorted index tuples (the order of A's sym()); coefficients transcribed from geometry.py
w=[-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931]
from itertools import combinations_with_replacement as cwr
orbs=[]
for I in cwr(range(3),3):
    for J in cwr(range(3,6),3):
        m=I+J; e=ex(*m)
        if wt(e)!=0: continue
        orbit={rot(e,r) for r in range(3)}
        tup=lambda e:tuple(sorted(sum(([i]*e[i] for i in range(6)),[])))
        if tup(e)==min(tup(o) for o in orbit): orbs.append(orbit)
assert len(orbs)==12
P={o:wv%p for orbit,wv in zip(orbs,w) for o in orbit}
def rank(M):
    M=np.array(M,dtype=np.int64)%p; r=0
    for c in range(M.shape[1]):
        piv=next((i for i in range(r,M.shape[0]) if M[i,c]),None)
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; M[r]=M[r]*pow(int(M[r,c]),p-2,p)%p
        nz=np.nonzero(M[:,c])[0]
        for i in nz:
            if i!=r: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
    return r
Cdeg=[(1,1),(2,2)]
S2=[((0,0),(2,2)),((0,1),(3,3)),((1,1),(4,4))]
Sb=[(k,m) for k,(lab,dd) in enumerate(S2) for m in mons(*dd)]; Si={t:n for n,t in enumerate(Sb)}
Cb=[(i,m) for i,dd in enumerate(Cdeg) for m in mons(*dd)]; Ci={t:n for n,t in enumerate(Cb)}
def h1(cols):
    R=[]
    for lin,cub,bd in cols:
        for m in mons(*bd):
            v=[0]*len(Cb)
            for i,poly in enumerate((lin,cub)):
                for e,x in mul(poly,{m:1}).items(): v[Ci[(i,e)]]=(v[Ci[(i,e)]]+x)%p
            R.append(v)
    return len(Cb)-rank(R)
def h2(cols):
    R=[]
    for lin,cub,bd in cols:
        f=(lin,cub)
        for ci,cd in enumerate(Cdeg):
            for m in mons(bd[0]+cd[0],bd[1]+cd[1]):
                v=[0]*len(Sb)
                for j in (0,1):
                    k=[l for l,_ in S2].index(tuple(sorted((j,ci))))
                    for e,x in mul(f[j],{m:1}).items(): v[Si[(k,e)]]=(v[Si[(k,e)]]+x)%p
                R.append(v)
    nf=rank(R)
    for k,dd in ((1,(0,0)),(2,(1,1))):
        for m in mons(*dd):
            v=[0]*len(Sb)
            for e,x in mul(P,{m:1}).items(): v[Si[(k,e)]]=x
            R.append(v)
    return len(Sb),nf,len(Sb)-rank(R)
random.seed(159)
for s in [0,1,random.randrange(2,p)]:
    cols=columns(s)
    print('s=',s,' h1(V)=',h1(cols),' (h0(S2C), rank f-part, h2(W)) =',h2(cols))
