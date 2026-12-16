from z3 import *
import sympy as S
def no(label,*args):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==unsat
 print(label,'unsat')
d,g,x,y,m,q,r=Reals('d g x y m q r')
no('positive inverse',q>=0,d>=0,g>=0,16*d*q<17,17*g<=16,1-q*d*g<=0)
no('calibration',q>0,d>0,x!=y,1+x*q*d==1+y*q*d)
no('two-wave match',4*x==4*q+r,y==q+r,m==q+4*r,m!=5*y-4*x)
q,r,t,h=S.symbols('q r t h',positive=True)
f=q/(q+t);j=r/(r+t)
a=f*j-f-j
b=t*f*j
assert S.simplify(1+a-t*t/((q+t)*(r+t)))==0
assert S.simplify(q*a+b+q*f)==0
assert S.simplify(r*a+b+r*j)==0
print('continuum cross term and Ward contractions')
