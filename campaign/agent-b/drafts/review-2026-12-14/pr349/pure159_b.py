"""Agent B check of LAW-0159's pure-degree claim: on any rational curve of bidegree (k,0) or (0,k)
in P2xP2 (the curve need not lie in X; the argument is about the restricted monad map), the
spin-twisted section map H0(B|C(-1)) -> H0(C|C(-1)) has a determinant independent of the
first-three-column shear s.  On a mixed (1,1) curve it should depend on s."""
import random, numpy as np
from higgs159_b import columns, p, rank
import sympy as sp
t0,t1=sp.symbols('t0 t1')
def curve(k1,k2,rng):
    bf=lambda k:[sum(rng.randrange(p)*t0**i*t1**(k-i) for i in range(k+1)) for _ in range(3)]
    if k1==0: X=[rng.randrange(p) for _ in range(3)]
    else: X=bf(k1)
    if k2==0: Y=[rng.randrange(p) for _ in range(3)]
    else: Y=bf(k2)
    return X+Y
def ev(poly,pt):
    return sp.expand(sum(c*sp.prod([pt[i]**e[i] for i in range(6)]) for e,c in poly.items()))
def coeffs(expr,n):
    P=sp.Poly(expr,t0,t1) if expr!=0 else None
    return [int(P.coeff_monomial(t0**i*t1**(n-i)))%p if P else 0 for i in range(n+1)]
def det(cols,pt,k1,k2):
    tdeg=[k1+k2-1,2*(k1+k2)-1]          # twisted target degrees
    rows=[]
    ent=[[ev(f,pt) for f in (lin,cub)] for lin,cub,_ in cols]
    for (lin,cub,bd),(e0,e1) in zip(cols,ent):
        sd=bd[0]*k1+bd[1]*k2-1
        for i in range(sd+1):
            m=t0**i*t1**(sd-i)
            rows.append(coeffs(sp.expand(e0*m),tdeg[0])+coeffs(sp.expand(e1*m),tdeg[1]))
    M=sp.Matrix(rows) if rows else sp.Matrix([])
    assert M.shape[0]==M.shape[1]==sum(d+1 for d in tdeg)
    return int(M.det(method='bareiss'))%p
rng=random.Random(20261214)
for k1,k2 in [(1,0),(2,0),(3,0),(0,1),(0,2),(1,1),(2,1)]:
    pt=curve(k1,k2,rng)
    ds=[det(columns(s),pt,k1,k2) for s in [0,1,rng.randrange(p),rng.randrange(p)]]
    print((k1,k2),'det for s = 0,1,r1,r2:',ds,' s-independent:',len(set(ds))==1)
