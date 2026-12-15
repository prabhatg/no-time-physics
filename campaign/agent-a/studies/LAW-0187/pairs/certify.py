"""Certify all periodic primary minima by exact cubic orbits and interval separation."""
from flint import arb,ctx
from functools import lru_cache
from collections import Counter
from itertools import product
from pair import *
ctx.prec=160
def key(n,L):
    return tuple(sorted(min(int(a)%L,(-int(a))%L) for a in n))
@lru_cache(None)
def pole(k,L):
    B=1
    for a in k:B*=(2+(arb(2*a)/L).cos_pi())/3
    # 1 + 2*((1 + m^2/(6h))/B - 1)/q_t
    return (1+3*(arb(151)/150/B-1)).acosh()
for L in [4,6,8]:
    for r in RAYS:
        reps=Counter(tuple(sorted((key(k,L),key(np.array(r)-k,L)))) for k in points(L))
        assert sum(reps.values())==L**3
        E={pair:sum(pole(j,L) for j in pair) for pair in reps}
        i=min(E,key=lambda k:float(E[k]))
        base=E.pop(i)
        assert all(e>base for e in E.values())
        low,n,gap=threshold(model(L,r))
        assert reps[i]==n and abs(float(base)-low)<1e-12
        assert all((e-base)>arb(repr(float(gap-1e-11))) for e in E.values())
        print(L,ray(r),ray(i[0])+'+'+ray(i[1]),reps[i],base.str(16),'strict other orbits',len(E))
