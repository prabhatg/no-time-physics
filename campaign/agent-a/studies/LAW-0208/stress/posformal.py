from z3 import *
from sympy import Matrix, Rational as R, symbols, simplify, exp, diff
def check(name,*conditions):
 s=SolverFor('QF_NRA')
 s.add(*conditions)
 assert s.check()==unsat
 print(name,'unsat')
m,p,w,d,f,r=Reals('m p w d f r')
check('forward',m>0,w>0,r==2*m*w,d*r==1,f==2*m*m*d,r*f!=2*m*m)
check('kinetic and pressure',m>0,w==m*m,p==-2*m*m,Or(w+p!=-m*m,2*w+p!=0))
x,l=symbols('x l',positive=True)
psi=exp(-l*x)
assert simplify(-diff(psi,x,2)-2*diff(psi,x)/x-2*l*psi/x+l*l*psi)==0
print('Coulomb radial equation')
for nodes in ([R(4)],[R(1),R(4)],[R(1,4),R(1),R(4)]):
 T=Matrix([[x**j for j in range(len(nodes))] for x in nodes])
 v=T.inv()[0,:]
 print('interpolation',nodes,v,'amplification',sum(abs(z)/x for x,z in zip(nodes,v)))
