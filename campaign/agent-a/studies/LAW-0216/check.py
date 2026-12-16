import numpy as np
from scipy.integrate import quad
from scipy.special import jv,kv,gamma
from math import factorial,pi,sqrt
from itertools import product
from fractions import Fraction as R
import z3 as z
# Independent compact-then-decaying radial Laplace check. t=1.
for Q in [.25,1,4,16]:
 for m in range(1,7):
    def f(s):
        if m==1:return jv(1,s)/(4*pi*s)
        return (-1)**m*(2*s)**(m-2)*jv(m-2,s)/(2*pi*4**(m-1)*factorial(m-1))
    def row(r):
        p=252*r*r/(1+r)**10
        h=r*r/(1+r*r)
        prob=2**(-m)*(1/(m+1))**(m+1)*h**m
        s=m*r
        # C1 and shell weight appear as a product
        wC=2*m**4*r**3*f(s)/(p*prob)
        return prob*p*wC/s**2*2*pi*s*kv(1,s*sqrt(Q))/sqrt(Q)
    numeric,err=quad(row,0,150/m,epsabs=1e-14,epsrel=1e-12,limit=300)
    if m==1:numeric-=1/Q
    target=(-1/(Q+1))**m
    print('q m transform target pass',Q,m,'%.10g'%numeric,'%.10g'%target,abs(numeric/target-1)<1e-7)
    assert abs(numeric/target-1)<1e-7
# Forced product, all nonempty strict subproducts
for m in range(2,10):
    signs=np.array([(*v,-np.prod(v)) for v in product([-1,1],repeat=m-1)])
    for mask in range(1,2**m):
        ids=[i for i in range(m) if mask>>i&1]
        assert signs[:,ids].prod(1).sum()==(-len(signs) if len(ids)==m else 0)
    print('branch signs subsets',m,2**m-1)
def prove(label,assumptions,want=z.unsat):
    s=z.Solver();s.add(*assumptions)
    r=s.check()
    print(label,r);assert r==want
    if r==z.sat:print('witness',s.model())
# physical controls on bounded activation words
for m in (1,2,3,6):
    v=z.IntVector('c',m+2)
    prove('long path '+str(m),[v[0]>=0,v[-1]<=m]+[v[i+1]==v[i]+1 for i in range(m+1)])
a,g=z.Reals('a g')
prove('repair finite costs violated',[a==z.Q(5,2),g==1,z.Or(a+g<=3,a>=3,a+2*g>=5)])
prove('unthinned obstruction',[g==0,a+g>3,a<3])
# Primitive future null pair in chamber. Total norm 2 forces height 2:
# t²−sum x² >= t²−(t−1)²−1=2t−2 when spatial sum<=t, max<=t−1.
t=z.Int('t')
prove('pair height 3 or higher',[t>=3,2*t-2<=2])
v=[(1,x,y,w) for x,y,w in product(range(-1,2),repeat=3) if x*x+y*y+w*w==1]
pairs=[(a,b) for a,b in product(v,repeat=2) if tuple(x+y for x,y in zip(a,b))==(2,1,1,0)]
assert len(pairs)==2
print('pair splittings',pairs)
# 1+1 repeated kernels at timelike displacement T=2
for m in [1,2,3]:
 print('two dimensions',m,R(1,2*factorial(m-1)**2))
# veto audit at ten hypothetical controls, 130000 fresh attempts per test
from flint import arb as A,ctx
ctx.prec=180
p=A(641308975)/2147483647
gap=A((641308975**2+1)//2)/2147483647**2-p**3-A('.01')
for N in [130000,170000]:
 cap=10*(-N*gap**2/2).exp()
 print('ten readout family bound',N,cap.str(10))
assert cap<.05
