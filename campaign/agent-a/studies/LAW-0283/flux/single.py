"""Aggregate single-link response. Second evaluator using raw finite-box normalization."""
from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
from flux import T,A,I,place,shift,edges,cycles,orbit,colors
def evaluation(c):
    occupied=edges(c)
    # Include every candidate external root, without discarding disconnected products.
    # Anchored walks with at most 4 steps in either direction lie in this distance band.
    L=-6;H=7
    edgesites=set(c)
    sites=edgesites|{shift(v,i) for v in occupied for i in I}
    nearby=sites|{shift(v,i,-1) for v in sites for i in I}
    assert all(L<=min(v) and max(v)<H for v in nearby)
    n=(H-L)**4
    def rows(x):
        for k,w in T.items():
            if all(k[i]>0 for i in occupied[x]):
                yield sum(k)//2,w,place(x,[v-(i in occupied[x]) for i,v in enumerate(k)])
    z3=z4=F(0)
    for terms in product(*(rows(x) for x in occupied)):
        order=sum(a for a,w,d in terms)
        if order>4:continue
        f=4;D={}
        for a,w,d in terms:f*=w;D.update(d)
        term=f*colors(D,c)
        if order==4:z4+=term;continue
        z3+=term
        z4+=term*(n-len(nearby))*6*12*A
        for x in nearby-occupied.keys():
            for pair in combinations(I,2):
                d=place(x,[int(j in pair) for j in I])
                z4+=f*A*colors({**D,**d},c)
    return z3/A**3,(z4-z3*n*6*12*A)/A**4
u=v=0
for n in (4,6,8):
    reps=Counter(orbit(c) for c in cycles(n) if len(edges(c))<=4)
    for c,k in reps.items():
        a,b=evaluation(c)
        u+=a*n*k/4;v+=b*n*k/4
assert (u,v)==(888,-566832)
print('single-link response in scaled u^3,u^4',u,v)
