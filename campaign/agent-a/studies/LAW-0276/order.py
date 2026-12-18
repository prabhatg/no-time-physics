"""Exact finite poset obstruction, single shared layer stencil, arbitrary diagonal weights."""
from fractions import Fraction as F
from math import comb
import sympy as s
from z3 import Reals, Solver, unsat,sat
N=8
# 0 bottom, 1-3 kicks, 4-6 middle, 7 common detector
covers=[(0,1),(0,2),(0,3),(2,4),(3,5),(3,6),(1,7),(4,7),(5,7),(6,7)]
past=s.zeros(N,N)
for i,j in covers:past[j,i]=1
for k in range(N):
    for j in range(N):
        for i in range(N):
            if past[j,k]*past[k,i]:past[j,i]=1
counts=past*past
e=s.symbols('e')
def layer(n):
    return sum(comb(n,k)*e**k*(1-e)**(n-k)*c for k,c in enumerate([1,-9,16,-8]) if k<=n)
W=past.applyfunc(lambda x:x)
for j in range(N):
    for i in range(j):
        if past[j,i]:W[j,i]=layer(int(counts[j,i]))
print('intervening counts',list(counts[7,1:4]))
print('W',*[s.expand(W[7,i]) for i in [1,2,3]])
dy,dm,dt=s.symbols('dy dm dt',nonzero=True)
def retarded(d):
    M=s.diag(*d)-e*W
    L=M.inv(method='DM')
    return [s.factor(L[7,i]) for i in [1,2,3]]
v=retarded([1,dy,dy,dy,dm,dm,dm,dt])
print('symbolic inverse elements',v)
assert s.simplify(v[2]-2*v[1]+v[0]-35*e**2*v[0])==0
# Test exact curvature-subtracted order propagation with bottom as fixed boundary.
for eps in [s.Rational(1,10),s.Rational(1,50),s.Rational(1,100)]:
    A=eps*W.subs(e,eps)
    def modes(mu):
        d=list(A*s.ones(N,1))
        d=[1]+[t+mu for t in d[1:]]
        assert min(d)>0
        return (s.diag(*d)-A).inv()[7,1:4]
    U=modes(0)-modes(s.Rational(1,10))
    assert s.simplify(U[2]-2*U[1]+U[0]-35*eps**2*U[0])==0
    print('eps, common detector relative gain, minimax floor',eps,*[float(i/U[0]) for i in U],float(35*eps**2/(3+abs(1-35*eps**2))))
# A different order-only kernel can implement exact membership if the stencil is relinquished.
Z=s.eye(N)+past
D=Z.inv()
assert D*Z==s.eye(N)
print('Mobius detector row',list(D[7,:]))
def test(name,*args,result=unsat):
    q=Solver();q.set(timeout=5000);q.add(*args);v=q.check();print(name,v);assert v==result
E,a,b,c,x,h,t,p=Reals('E a b c x h t p')
test('order_exact',E>0,a==1,(1-10*E)*a+b==1,(1-20*E+35*E**2)*a+2*b==1)
test('extra_contact',E==.1,a==1,(1-10*E)*a+b==1,(1-20*E+35*E**2)*a+2*b+c==1,result=sat)
test('twomode',x>=0,x<=1,2*(1+x+x*x)>3*(1+x))
test('symmetric_hessian',a!=0,b==0,a==b)
test('late_crossing',x+1>0,20*x>=13*(1+x),x<=.95)
test('small_beta',a>=0,a<=.00784,b>=0,b<=2.824*1.95,h>=0,h<=22,a*b*h>=.95)
test('growth_needed',h>=0,h<=14,b>=0,b<=2.726,a>=0,a<=.00784,h*b*a>=.3)
test('front_floor',h>=0,h<=.102,a>=1.22735,b>=1-h,a*b<=1+h)
test('retune_source',a>1.22735,b>0,b*a==1,result=sat)
test('energy_nec',h>=0,t>=0,p>=0,x==h**2+t**2+p,x<0)
test('stress_twin',x*x==1,h*h==1,x!=h,(x-h)**2>0,result=sat)
