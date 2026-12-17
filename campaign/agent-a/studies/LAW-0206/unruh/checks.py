from z3 import Reals,SolverFor,unsat
x,y,g,u,v=Reals('x y g u v')
for label,test in [
 ('individual detailed balance', [x>1,g>0,u*(x-1)==g,v==u+g,u*x!=v]),
 ('scale', [g>0,x>0,y>0,(x*g)*(y/g)!=x*y]),
 ('two-temperature mixing changes the ratio', [x>1,y>1,x!=y, u==1/(x-1)+1/(y-1), v==2+u,v*v>=u*u*x*y]),
 ('common spectral factor',[u>0,v>0,g>0,g*u/(g*v)!=u/v])]:
    s=SolverFor('QF_NRA');s.add(*test);assert s.check()==unsat
    print(label,unsat)
