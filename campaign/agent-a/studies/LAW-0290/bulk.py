"""Full 9 moves. Count only translates with a nonzero string overlap."""
from stencil import stencil,Counter
from itertools import combinations
from fractions import Fraction as Q

def shift(e,u):
    return tuple(tuple(x+y for x,y in zip(p,u)) for p in e[:2])+(e[2],)
def vector(e):
    return tuple(x-y for x,y in zip(e[0],e[1]))+(e[2],)
def overlap(R):
    m=Counter()
    for i in range(R):
        for e,v in stencil(0,1,False).items():m[shift(e,(i,0,0))]+=(-1)**i*v
    assert sum(x*x for x in m.values())==4*R+2
    series=Counter()
    for i,j in combinations(range(3),2):
        for c in (0,1,2):
            w=stencil(i,j,c==2,c%2)
            norm=sum(v*v for v in w.values())
            shifts={tuple(a-b for a,b in zip(e[0],f[0])) for e in m if m[e] for f in w if vector(e)==vector(f)}
            for u in shifts:
                values=[(m[shift(f,u)],v) for f,v in w.items()]
                dot=sum(a*b for a,b in values)
                for sign in (-1,1):
                    cost=2*(norm+sign*dot)
                    assert cost>0
                    series[(i,j,c)]+=Q(1,2*norm)
                    if all(abs(a+sign*2*b)<=4 for a,b in values):
                        series[(i,j,c)]-=Q(1,cost)
    return series
old=overlap(20)
slope=None
for R in (21,22,24,28,32,40):
    g=overlap(R)
    diff={k:(g[k]-old[k])/(R-20) for k in g}
    if slope is None:
        slope=diff
        print('slopes by plane and copy (2 shear)',slope)
    assert slope==diff
    print('R',R,'potential c2',sum(g.values()),'tension c2',sum(diff.values()))
