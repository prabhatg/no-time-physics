"""Exact doubled coordinates and exhaustive small dual component tests."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from math import prod
from fractions import Fraction as F

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def label(c):
    assert len({x%2 for x in c})==1
    if c[0]%2==0:return 'V' if sum(c)%4==2 else 'A'
    return 'B' if sum(c)%4==0 else 'C'
def sq(x):return sum(i*i for i in x)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
unit=[tuple(2*(j==i) for i in range(4)) for j in range(4)]
rays=sorted([tuple(k*v for v in u) for u in unit for k in (-1,1)]+list(product((-1,1),repeat=4)))
def opposite(c,F):
    # Reflection of center about barycenter of the tetrahedron.
    d=tuple(sum(z) for z in zip(*F))
    assert all(x%2==0 for x in d)
    return sub(tuple(x//2 for x in d),c)
def verify(c):
    nr=[add(c,d) for d in rays if label(add(c,d))=='V']
    assert len(nr)==8
    others=set()
    for f in combinations(nr,4):
        if not all(sq(sub(x,y))==8 for x,y in combinations(f,2)):continue
        d=opposite(c,f)
        assert d not in others and label(d) not in ('V',label(c))
        others.add(d)
        cand={add(f[0],v) for v in rays if all(sq(sub(add(f[0],v),x))==4 for x in f)}
        assert cand=={c,d}
        assert all(sub(sub(x,c),sub(y,c))==sub(sub(x,d),sub(y,d)) for x,y in combinations(f,2))
    assert len(others)==16
    print('center',label(c),sorted(Counter(map(label,others)).items()))
    assert set(Counter(map(label,others)).values())=={8}
for c in [(0,0,0,0),(1,1,1,1),(-1,1,1,1)]:verify(c)

def multiplicity(n,edges):
    seen=set();weight=1
    for i in range(n):
        if i in seen:continue
        comp={i}
        for _ in range(n):
            for u,v in edges:
                if u in comp or v in comp:comp.update((u,v))
        seen.update(comp)
        links=[e for e in edges if e[0] in comp]
        if len(links)==len(comp)-1:weight*=len(comp)
        elif len(links)==len(comp):weight*=2 if len(set(links))==len(links) else 1
        else:return 0
    return weight
for n in (3,4,5,6):
    count=0
    for m in range(n+1):
        for E in combinations_with_replacement(combinations(range(n),2),m):
            num={tuple(sorted(zip(E,A))) for A in product(*E) if len(set(A))==len(A)}
            assert len(num)==multiplicity(n,E)
            count+=1
    print('dual multigraphs',n,count)

# Inward Q4 variants
cube=tuple(product([0,2],repeat=4))
mid=(1,1,1,1)
active=[v for v in cube if label(v)=='A']
assert len(active)==8
for u in active:
    f=[x for x in cube if sq(sub(x,u))==4]
    assert len(f)==4 and all(label(x)=='V' for x in f) and opposite(u,f)==mid
assert all((k+1)**8>=9**k for k in range(9))
print('inward reassignments',multiplicity(9,[(i,8) for i in range(8)]))
print('Q4 bound on normalized coefficient per old','%.10g'%((9*317466)**(1/8)/75))
print('single coset upper n=64',F(1,9**8))
# Common old vertices in a single inward cube. The singled-out old-center
# bond is active before reassignment and absent afterwards.
x=unit[0]
c=(0,0,0,0)
assert label(x)=='V' and sq(sub(c,x))==sq(sub(mid,x))==4
assert c in active and c not in (set(active)-{c})|{mid}
print('single original link curvature, original vs shifted',F(8,3),0)
