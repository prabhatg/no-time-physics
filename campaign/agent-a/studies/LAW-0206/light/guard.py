import sympy as s
from z3 import Reals,SolverFor,unsat
b,t,q,x,y=Reals("b t q x y")
def prove(*a):
    z=SolverFor("QF_NRA");z.add(*a)
    assert z.check()==unsat
prove(b>=0,b<=1,2*b**3<2-3*(1-b*b))
prove(t>0,q>0,x>q,q*(t+x)>=x*(t+q))
prove(q>0,t>0,2*b**5+b**3*(5-2*b*b)!=5*b**3)
prove(2*b**3+2*b*(3-b*b)!=6*b)
print("Z3 density, lower bound and kernel monotonicity")
b,t,q=s.symbols('b t q',positive=True)
assert s.simplify(s.diff(4*(s.atanh(b)-b),b)-4*b**2/(1-b*b))==0
assert s.simplify(s.diff(4*q*s.log((t+q)/(t+4*q)),t)-12*q*q/((t+q)*(t+4*q)))==0
assert (9+3*4+3)/9==8/3
print("electric primitive and paired primitive exact")
