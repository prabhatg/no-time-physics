"""Fourier strip constants. No fit."""
from low import *
from z3 import Reals,SolverFor,unsat
a=A.pi()/8
for d in [box(fitted('phase')),[A(2)]]:
    if len(d)==1:
        # elementary charged velocity also <.99 on this lattice
        print('elementary',*charged([R(2)],R(99,100),True))
    u=A(1)/50
    C=sum(abs(v)*k**2*(k*a*u).cosh() for k,v in enumerate(d,1))/2
    D=sum(abs(v)*k**3*a*(k*a*u).cosh() for k,v in enumerate(d,1))/12
    assert C<14 and D<6
    assert lr(d,A('.004'))<(5 if len(d)==1 else 62)
    print('C<14 D<6 norm speed below',5 if len(d)==1 else 62)
# For Re(E²)≥x²−14/2500, x≥1, and |Im(E²)|≤2μ(.99x+6/2500)
# infer |Im E|<.996μ. z is the magnitude of Im E/μ.
x,r,z=Reals('x r z')
s=SolverFor('QF_NRA')
s.add(x>=1,r>=0,2500*r*r>=2500*x*x-14,
      2500*z*r<=2475*x+6,250*z>=249)
print('bad strip',s.check())
assert s.check()==unsat
