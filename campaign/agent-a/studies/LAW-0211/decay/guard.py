from z3 import *
from sympy import symbols, diff, cancel, integrate, expand, factorial, Rational as R
q,e,f,d,h,a,k,r,y,x,z=Reals('q e f d h a k r y x z')
def test(label,*cs):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    assert s.check()==unsat
    print(label,'unsat')
test('polarization',q*(e+h*k)-(d+h*q)*k!=q*e-d*k)
test('incoming real photon',q==0,d==0,q*e-d*k!=0)
test('clearing',x*y*z*y*x*z!=(x*y*z)**2)
test('nonzero rate difference',a>0,h>0,r>0,a*h/r<=0)
x,a,c,y=symbols('x a c y')
assert diff(c*x**4,x,2).subs(x,0)==0 and diff(c*x**4,x,4)==24*c
u=1+a
assert cancel(1/(y*(u-y))**2-(1/y**2+1/(u-y)**2+2*(1/y+1/(u-y))/u)/u**2)==0
# integrated energy weighting via two parametrizations
assert 3*integrate((1-x)**2*x**3,(x,0,1))==R(1,20)
assert 3*integrate(integrate((1-a)**2*a**2,(y,a,1)),(a,0,1))==R(1,20)
print('field derivatives, denominator, exact polynomial phase space passed')
