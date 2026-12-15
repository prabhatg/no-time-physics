"""Exact sign and model checks for the logarithmic reduction."""
from z3 import Reals, SolverFor, sat, unsat
r,x,y,d,b=Reals('r x y d b')
P=1+3*r+4*r**2
D=2*P+(1+r)**3
den=(1+r)**2*(1+r**2)
def check(name,expected,*assumptions):
    s=SolverFor('QF_NRA')
    s.add(*assumptions)
    status=s.check()
    print(name,status)
    assert status==expected
check('speed split attracts',unsat,r>0,r!=1,(r-1)*(1-r)*D>=0)
check('positive screening bound',unsat,r>0,r*r+1<2*r)
check('elasticity lower',unsat,5*r>=4,5*r<=6,100*r*D<=266*den)
check('elasticity upper',unsat,5*r>=4,5*r<=6,5*r*D>=16*den)
check('isotropic fixed ratio',sat,r>0,(1-r)*D==0)
# x=G/G0 and y=absolute split. Use E<4, hence y*x^4>=.2.
check('half strength and 1 percent incompatible',unsat,x>=1,x<=2,y>=0,100*y<=1,5*y*x**4>=1)
check('rounded gap compatible at weaker coupling',sat,x==3,100*y==1,5*y*x**4>=1)
# Independent coefficients of |p|² and (sum p)^2.
check('order diagonal eigenvalue can split',sat,d>0,d+4*b>0,d!=d+4*b)
check('inversion of just one axis kills cross term',unsat,d+4*b==d,b!=0)
