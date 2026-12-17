from z3 import *
def check(name,*constraints):
 s=SolverFor('QF_NRA')
 s.add(*constraints)
 assert s.check()==unsat
 print(name,'unsat')
x,y,z,b,d,p,q=Reals('x y z b d p q')
check('odd projection',x==-y,x-y!=2*x)
check('common shift',x+b*z==0,y+d*z==0,x*d!=y*b)
check('negative denominator',x>0,y>0,x*x==1+p*p+z*z,y*y==1+q*q+z*z,(x+y)**2<=(p-q)**2)
check('static limit',p>0,q>0, (1/p + 1/q)/2 != (p+q)/(2*p*q))
check('residual positive',x>0,y>0,x+y<=0)
