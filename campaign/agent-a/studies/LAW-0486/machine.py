"""Explicit battery exchange and controlled phase, plus the two extreme strings."""
from itertools import product
from math import cos,pi,sqrt
from fractions import Fraction as F

def apply(a,b,n,e,order):
    total=n+e
    sign=1
    for gate in order:
        if gate=='A' and a:
            if e and n<3: n,e=n+1,0
            elif not e and n>0: n,e=n-1,1
        if gate=='B' and b: sign*=(-1)**n
        assert n+e==total
    return (n,e,sign)
for order in ['ABAB','AABB','BAAB']:
    for n in range(4):
        v={}
        for a,b in product(range(2),repeat=2):
            m,e,s=apply(a,b,n,1,order)
            assert (m,e)==(n,1)
            assert s==(-1)**(a*b*(order=='ABAB' and n<3))
            v[a,b]=F(s,2)
        xz=sum(v[a,b]*v[1-a,b]*(-1)**b for a,b in v)
        zx=sum(v[a,b]*v[a,1-b]*(-1)**a for a,b in v)
        print(order,n,'XZ ZX',xz,zx,'pass',(2+xz+zx)/4)
# Explicit reachable support of each prefix of each shift-lifted qubit operation.
for k in range(1,17):
    for width in range(2*k-1,2*k+3):
        allowed=[]
        for n in range(width+1):
            active={n}
            for step in range(k):
                if 0 in active or width in active: break
                active={r+dr for r in active for dr in [-1,0,1]}
            else: allowed.append(n)
        assert allowed==list(range(k,width-k+1))
        assert any(n+1 in allowed for n in allowed)==(width>=2*k+1)
    print(k,'first span',2*k+1)
# Moment of a sine state and extremal agreement probability at insufficient width.
for m in range(1,17):
    from math import sin
    v=[sqrt(2/(m+2))*sin(pi*(i+1)/(m+2)) for i in range(m+1)]
    q=sum(x*y for x,y in zip(v,v[1:]))
    assert abs(q-cos(pi/(m+2)))<1e-12
    print(m,'optimal first harmonic %.9f'%q)
# Density of a one-gap kick, quadrature integrates degree two exactly.
for size in [8,32,128]:
    pts=[2*pi*i/size for i in range(size)]
    for x in [0,pi/4,pi/2,pi]:
        value=sum((1+cos(u))*(1+cos(v))*cos(x+u-v)
                  for u in pts for v in pts)/(2*size**2)
        assert abs(value-cos(x)/8)<1e-12
    print('phase grid',size,'passed')
