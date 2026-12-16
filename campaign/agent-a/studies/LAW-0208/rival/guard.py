import sympy as s
from z3 import Reals,SolverFor,unsat
t,u,n,x,y,z,q=Reals("t u n x y z q")
def prove(name,*args):
    sol=SolverFor("QF_NRA");sol.add(*args)
    a=sol.check();print(name,a);assert a==unsat
p=(n-t-u)**2-4*t*u
prove("open implies sum",x>=0,y>=0,(x+y)**2<n,x*x+y*y>=n)
prove("upper phase",t>=0,u>=0,p>(n-t-u)**2)
prove("lower phase",n>0,(n-4*t)*(n-4*u)>(n-2*(t+u))**2)
prove("lower difference",n>0,p<n*(n-2*(t+u)))
prove("product",t>=0,u>=0,(1-t)*(1-u)<1-t-u)
prove("chord",x>0,y>0,z>=0,z<=1,1/(z*x+(1-z)*y)>z/x+(1-z)/y)
prove("constant contact",t>=0,q>=0,t+q>0,t/(t+q)>1)
t,x=s.symbols("t x")
assert s.cancel(t/(t+1)-x).subs(t,x/(1-x)).simplify()==0
q=[s.Rational(1,4),1,4,16]
P=s.prod(x+(1-x)*r for r in q)
basis=[s.expand(P)]+[s.cancel(P*x/(x+(1-x)*r)) for r in q]
M=s.Matrix([[a.coeff(x,j) for j in range(5)] for a in basis])
print("moment determinant",M.det())
assert M.det()!=0
