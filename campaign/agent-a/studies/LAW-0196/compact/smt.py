"""Counterexamples to finite reductions must be UNSAT."""
from z3 import Reals, SolverFor, unsat


def check(tag, *bad):
    s=SolverFor('QF_NRA')
    s.add(*bad)
    assert s.check()==unsat, tag
    print(tag, 'UNSAT')


x,y,s,r,u,z,t,k=Reals('x y s r u z t k')
check('shift length',s>=0,s<=1,(s-s*s)+(1-s)>1)
check('radial derivative loss',x>=0,x<1,(1-x)*x>x)
check('collision per-leg budget',x>0,u>0,u*u==x,
      y>=1,y*y*x<1,y*x>=u)
check('detector mixed moment',x>0,y>=0,y<x/2,z>=x-y,
      t>0,k*t>=z*z,4*k*t<x*x)
check('odd response log convex',x>=0,x<=1,y>0,z>=0,y*y<=x*z,z<y*y)
# D(R)=R*(V(2R)-V(R)). A telescoping control and an exponential
# control with identical saturated cost and identical V(1).
check('Coulomb shell',r>=1,z*(r+1)*(2*r+1)==r*r,
      (1-2*z)*r>2)
check('exponential shell',r>=4,x>=16*r*r,
      y*x*x==r*(x-1),16*r*y>1)
# Positive monotone force. f_R bounded by preceding and following
# secants of V at dilations 1 +/- s when those endpoints are integral.
check('upper secant',0<s,s<1,u>=0,x>=0,
      z*s<=x-y, x*(1-s)<=k+u,y>=k-u,
      z*s*(1-s)>k*s+2*u)
check('lower secant',0<s,s<1,u>=0,
      z*s>=x-y,x>=k-u,y*(1+s)<=k+u,
      z*s*(1+s)<k*s-3*u)
