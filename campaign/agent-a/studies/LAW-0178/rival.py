from fractions import Fraction as F
from itertools import product
from math import comb
import sympy as sy
import z3 as z
x,y,w=sy.symbols('x y w')
def average(g):
    a=F(0)
    for powers,c in sy.Poly(g,x,y,w).terms():
        term=F(c)
        for k in powers:
            term*=F(comb(k,k//2),2**k) if k%2==0 else 0
        a+=term
    return a
T=(3-x-y-w)/8
rho=(2-x-y)/2
def E(g):return average(rho*g)
m=[E(T**j) for j in range(5)]
print('T moments',*[str(x) for x in m])
alpha=m[2]/m[1]
for W in [1,1+T-m[1],1+T*(T-alpha)]:
    print(W,'impulse',2*E(W),'n=1',8*E(T*W),'correction',8*(E(T*W)-m[1]))
    assert E(W)==1
assert 8*(m[2]-m[1]**2)==F(5,32)
print('a',alpha)
q,j,s,h,u,v,b,l,m0,m1,m2,m3=z.Reals('q j s h u v b l m0 m1 m2 m3')
def test(label,*args,allow=False):
    k=z.Solver()
    k.set(timeout=10000)
    k.add(*args)
    print(label,k.check())
    assert k.check()==(z.sat if allow else z.unsat)
    if allow:assert all(z.is_true(k.model().eval(g,model_completion=True)) for g in args)
test('local rival positive',1+q*(q-alpha)<=0)
test('impulse tuning',m1>0,m2==b*m1,m2-b*m1!=0)
test('strict higher moment',m1>0,m2==b*m1,m1*m3>m2*m2,m3-b*m2<=0)
test('unique linear weight',m1>0,u==1,u+v*m1==1,v!=0)
test('spectral ambiguity',q==0,u==1+q*(q-alpha),u==1,allow=True)
test('sine work identity',s==2*h,j*s-(j*(s*u+v)-j*(-s*u+v))/2!=2*j*h*(1-u))
test('mode gain',h>0,1-u>0,j>0,2*h*j*(1-u)<=0)
test('aliasing',s==4,u==s-2*l,l>3,l<4,u==s)
test('matched phase different energy',u==1,v==u+5,z.RealVal(32)*j==v-u,j>0,allow=True)
# Twisted square superposition. Direct application without Fourier transforms.
import numpy as np
from echo import adj,curl
for many in [0,1]:
    faces=np.zeros((3,9,9,9))
    faces[2,0,0,0]=1.
    if many:
        faces[0,0,0,0]=-1
        faces[1,1,1,0]=1
        faces[1,1,2,1]=-1
    J=4*adj(faces)
    T0=adj(curl(J))
    Z=J+adj(curl(T0))-float(alpha)*T0
    print('irregular',many,'H kick and n=1, rival',np.sum(J*J)/2,2*np.sum(J*T0),'%.10f %.10f'%(np.sum(J*Z)/2,2*np.sum(Z*T0)))
    if not many:assert abs(2*np.sum(Z*T0)-float(8*(m[1]+m[3]-alpha*m[2])))<1e-10
