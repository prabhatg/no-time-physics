from z3 import *
x,y,u,v,a=Reals('x y u v a')
s=SolverFor('QF_NRA')
s.add(x>0,x<1/2,y>0, y*x*(1-x)*(1-2*x)<=0)
assert s.check()==unsat
s=SolverFor('QF_NRA')
s.add(x>0,x<1,u*(1+x)==1,v*(1-u+x*x*u)==x*x*u,u+v!=1)
assert s.check()==unsat
print('strict binomial tail improvement and symmetric threshold unsat')
