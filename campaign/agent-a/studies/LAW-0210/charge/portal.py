from z3 import Ints,Reals,SolverFor,sat,unsat
e,f,s,n,p=Ints('e f s n p')
z=SolverFor('QF_LIA')
z.add(e==-1,n==0,-f+e+n==0,s-e+n==0,p+e+e==0)
assert z.check()==sat
z.add(f+s+p!=0)
assert z.check()==unsat
print('portal relation unsat')
z=SolverFor('QF_LIA')
z.add(e==-1,n==0,-f+e+n==0,s-e+n==0,p+e+e==0)
from z3 import Or
z.add(Or(f!=-1,s!=-1,p!=2))
assert z.check()==unsat
print('unique singlet charges unsat')
x,b=Reals('x b')
z=SolverFor('QF_NRA')
z.add(x>=0,x<=1,b>=0,b*b<=1-x,2*b>2-x-x*x/4)
assert z.check()==unsat
print('quadratic envelope unsat')
