"""Equal four-volume FLRW blocks. Integer outward steps and Arb for derived bounds."""
import hashlib
from pathlib import Path
from itertools import permutations
from math import isqrt
from fractions import Fraction as F
from flint import arb as R, ctx
ctx.prec=192
P=10**14
U=12
print('plan',hashlib.sha256(Path('conserveplan.md').read_bytes()).hexdigest())
def box(pair):
    l,h=pair
    assert l<=h
    return R(l).union(R(h))/P
def step(u,m,V,n):
    a,b=u
    c,d=m
    assert c>=0 and V>0
    def slope(energy,vol):
        return isqrt((V*vol+energy)*P**2//vol)
    for _ in range(n):
        b+=(3*(slope(d,a)+1)+5*n-1)//(5*n)
        a+=3*slope(c,b)//(5*n)
    return a,b
def contrast(x,y,z):
    return (x-y)**4-(x-y)**2*(x+y-2*z)**2
def path(initial,marks,n):
    V=4
    u=P,P
    m=initial,initial
    cells=[]
    weighted=[]
    for j,x in enumerate(marks,1):
        u=step(u,m,V,n)
        assert u[1]<P*U
        cells.append(box(u))
        prev=box(m)/box(u)+V
        V+=x
        assert V>0
        m=m[0]-max(x*u[0],x*u[1]),m[1]-min(x*u[0],x*u[1])
        assert (prev-box(m)/box(u)-V).contains(0)
        if m[1]<0:return j,cells,box(m),None,None
        assert m[0]>=0
        weighted.append(x*box(u))
    assert V==4
    dy=V+box(m)/U-(4+R(initial)/(P*U))
    assert (dy+sum(weighted)/U).contains(0)
    if any(marks):
        assert dy*next(x for x in marks if x)>0
    else:
        assert dy.contains(0)
    return 0,cells,box(m),dy,contrast(*weighted)
def output(x):
    return x.str(9) if x is not None else 'missing'
cases=sorted(permutations((-1,0,1)))+[(0,0,0)]
assert sum(contrast(*m) for m in cases)==0
for initial in [20*P,7*P//2,P]:
    print('dust',F(initial,P),'marks | first failure | u | final or attempted comoving dust | held-out delta H2 | Q(comoving)')
    old=[]
    for n in (128,2048):
        results=[path(initial,m,n) for m in cases]
        if old:
            for m,a,b in zip(cases,old,results):
                assert a[0]==b[0]
                assert all(x.overlaps(y) for x,y in zip(a[1],b[1]))
                assert a[2].overlaps(b[2])
                if not a[0]:
                    assert a[3].overlaps(b[3]) and a[4].overlaps(b[4])
                print(m,b[0],*[output(z) for z in b[1]],*map(output,b[2:]))
        old=results
        for size in (6,7):
            live=[i for i in range(size) if not results[i][0]]
            if not live:
                print(n,'no survivors',size)
                continue
            Q=F(sum(contrast(*cases[i]) for i in live),len(live))
            Qm=sum(results[i][4] for i in live)/len(live)
            print('substeps alive total E[Q] E[Q(comoving)]',n,len(live),size,Q,output(Qm))
            if initial==20*P: assert Q==0 and len(live)==size and not Qm.contains(0)
            if initial==7*P//2: assert Q!=0 and len(live)<size
