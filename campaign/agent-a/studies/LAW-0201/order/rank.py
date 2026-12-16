"""Uniform bound on the spectral distance of normalized history Grams."""
from fractions import Fraction as Q
from z3 import SolverFor,Reals,unsat
x,y,u,v,t=Reals('x y u v t')
def check(label,*h):
    s=SolverFor('QF_NRA')
    s.add(*h)
    assert s.check()==unsat
    print(label,'unsat')
check('single mode entry discrepancy',x*x+y*y==1,u*u+v*v<=Q(1,1024**2),
      (x-u)**2+(y-v)**2<=Q(99,100)**2)
# ||A|| <= r||w|| for the directed cover recursion.
# T=(I-A)^-1 A, history Gram is I+T+T*.
for gain in [Q(1),Q(3,5)]:
    r=138*gain/1024
    radius=2*r/(1-r)
    check('Gram perturbation '+str(gain),u>=0,u<=r*(1+u),2*u>radius)
    print('gain',gain,'spectral discrepancy vs rank-deficient Gram at least',1-radius)
    for n in [128,256,512,1024]:
        # If every entry differs by <=.01, Frobenius norm <=n/100
        # but nullity>=n-64 requires F^2 >= (n-64)*(1-radius)^2.
        print(n,'rank 64 entry gate excluded',Q(n,100)**2 < (n-64)*(1-radius)**2)
        assert Q(n,100)**2 < (n-64)*(1-radius)**2
