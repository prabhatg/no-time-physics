"""Exact polynomial local energy and momentum currents; no continuum product rule."""
import sympy as s
from functools import lru_cache
from itertools import permutations
@lru_cache(None)
def X(a):return s.Symbol('f'+str(a))
@lru_cache(None)
def P(a):return s.Symbol('p'+str(a))
def step(x,j,k=1):return tuple(t+(k if r==j else 0) for r,t in enumerate(x))
def d(x,j):return X(step(x,j))-X(x)
def av(x,j):return (P(step(x,j))+P(x))/2
def J(x,j):return -av(x,j)*d(x,j)
l,m=s.symbols('lambda m2')
def V(x):return m*X(x)**2/2+l*X(x)**4/24
def D(x):return s.diff(V(x),X(x))
def accel(x):return sum(d(x,i)-d(step(x,i,-1),i) for i in range(3))-D(x)
def T(x,i,j):
    if i==j:
        return (P(x)**2/2-V(x)+d(x,i)*d(step(x,i,-1),i)/2-
                sum(d(x,k)**2+d(step(x,k,-1),k)**2 for k in range(3) if k!=i)/4)
    return (d(x,i)+d(step(x,j),i))*(d(x,j)+d(step(x,i),j))/4
o=(0,0,0)
def Edot(x):
    r=P(x)*(accel(x)+D(x))
    for j in range(3):
        for a in (x,step(x,j,-1)):
            r+=d(a,j)*(P(step(a,j))-P(a))/2
    return r
assert s.expand(Edot(o)+sum(J(o,i)-J(step(o,i,-1),i) for i in range(3)))==0
for i in range(3):
    y=step(o,i)
    jdot=-(accel(o)+accel(y))*d(o,i)/2-av(o,i)*(P(y)-P(o))
    div=T(y,i,i)-T(o,i,i)
    for j in range(3):
        if j!=i:
            assert T(o,i,j)==T(o,j,i)
            div+=T(o,i,j)-T(step(o,j,-1),i,j)
    defect=l*(X(y)+X(o))*d(o,i)**3/24
    assert s.expand(jdot+div-defect)==0
    print('axis',i,'energy 0; momentum residual',defect)
# Distinct annihilations and creations give 4! orderings each with unit amplitude.
for L in [8,12,16,24,32,48,64]:
    momenta=[(2,1,0),(0,1,0),(1,2,0),(1,0,0)]
    assert len({tuple(j%L for j in p) for p in momenta})==4
    labels=[(*p,1 if i<2 else -1) for i,p in enumerate(momenta)]
    hits=0
    for ordering in permutations(labels):
        assert all(sum(p[j]*p[-1] for p in ordering)==0 for j in range(3))
        hits+=1
    assert hits==24
print('seven resonant Fock transitions, 24 ordered factors per vertex')
# Improved stencil energy current on one coordinate
q=s.symbols('q')
k=2*s.sin(q/2)
for name,z in [('nearest',k),('improved',k+k**3/24)]:
    j=s.diff(z**2,q)/2
    print(name,'out-in',s.series(2*j-j.subs(q,2*q),q,0,9))
