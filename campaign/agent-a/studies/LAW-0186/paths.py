from z3 import *
a,b,c,d,u,v,w=Reals('a b c d u v w')
def check(label,*conds):
 s=SolverFor('QF_NRA');s.set(timeout=8000);s.add(*conds);t=s.check();print(label,t);assert t==unsat
check('strict arithmetic',a>0,b>0,a!=b,u>0,v>0,u*u==b,v*v==a,(a+b)*u*v<=2*a*b)
check('general projection',a>0,b>0,c>0,a!=b,2*c==a+b,c*c<=a*b)
check('half-link lift',a*a<=1,b*b<=1,w>=0,2*w*a*b>w*a*a+w*b*b)
check('improved kinetic forces two axes',a>=0,b>=0,c>=0,d>=0,b+2*c+d==0,b+3*c+3*d>0)
check('nonconstant offset',a!=b,u!=v,a*u+b*v==a*v+b*u)
