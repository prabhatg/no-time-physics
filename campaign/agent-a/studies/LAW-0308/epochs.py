"""Intrinsic block boundaries by ordinal sum. Aggregate each natural extension exactly."""
from orders import *
from fractions import Fraction as F
from sympy import Matrix
from math import log2
def norm2(v):return sum(x*x+y*y for x,y in v.values())
def add(v,w):
    for i,(x,y) in w.items():
        a,b=v.get(i,(0,0));v[i]=(a+x,b+y)
def compose(r,s):
    mask=(1<<len(r))-1
    return r+tuple(mask+(v<<len(r)) for v in s)
def mult(z,t):
    x,y=z;a,b=t
    return x*a-y*b,x*b+y*a
def run(B,kind):
    labels=list(multiplicity[B]);D=comb(B,2)
    A={r:tuple(vec(r,'plane',D)) if kind=='phase' else (1<<(D-sum(marks(r))),0) for r in labels}
    U={r:{r:v} for r,v in A.items()};sizes=[]
    while True:
        n=len(next(iter(U)))
        dims=Matrix([[int(q in u and u[q]!=(0,0)) if n==B else
                         (u[q][0]//A[q][0] if A[q][0] else u[q][1]//A[q][1]) if q in u else 0
                         for q in labels] for u in U.values()])
        sizes.append(dims.rank() if n<B else len(labels))
        assert min(norm2(w) for w in U.values())>0
        if n==0:break
        W={}
        for r in multiplicity[n-1]:
            u={}
            for q in children(r):add(u,U[canon[n][q]])
            W[r]=u
        # independent per-label restriction, including all alternative birth orders
        for r in hist[n-1]:
            u={}
            for q in children(r):add(u,U[canon[n][q]])
            assert u==W[canon[n-1][r]]
        U=W
    root=U[()];total=norm2(root)
    assert root=={r:(x*multiplicity[B][r],y*multiplicity[B][r]) for r,(x,y) in A.items()}
    probs={r:F(x*x+y*y,total) for r,(x,y) in root.items()}
    assert sum(probs.values())==1
    q=f=t=F(0);entropy=0
    for r,v in probs.items():
        j=sum(sum(a.bit_count() for a in induced(r,s))==1 for s in combinations(range(B),3))
        f+=j*v/comb(B,3)
        q+=v*(D-marks(r)[1])/D
        t+=int(twolabs(r))*v
        entropy-=float(v)*log2(float(v))
        print('class',B,kind,','.join(map(str,r)),v,j,int(twolabs(r)))
    for k in [1,2,10,100]:
        pair=1-(1-q)*F(k*D,comb(k*B,2))
        tripleRate=f*F(k*comb(B,3),comb(k*B,3))
        print('moments',B,kind,k,pair,tripleRate)
    print('summary',B,kind,'ranks',*sizes[::-1],'q',q,'P1',f,'twoLabs',t,'H %.8g'%entropy)
    if B==5:print('mask86',kind,probs[canon[B][lab]])
    if B==3:
        # Any ideal of equal size in a sum of two blocks cuts at the unique join.
        finals=Counter()
        for r in hist[B]:
            for s in hist[B]:
                h=compose(r,s)
                finals[canon[6][h]]+=1
        assert len(finals)==25
        for r,s in product2(labels):
            u=canon[6][compose(r,s)]
            assert multiplicity[6][u]==finals[u]==multiplicity[B][r]*multiplicity[B][s]
            a,b=mult(root[r],root[s])
            assert F(a*a+b*b,total**2)==probs[r]*probs[s]
        print('two-block memory and product weights checked',kind)
def product2(labels):
    return ((i,j) for i in labels for j in labels)
for b in [3,4,5,6]:
    for name in ['phase','real']:run(b,name)
