from z3 import *
a,b,c,d,u,v,m,q=Reals('a b c d u v m q')
def check(tag,*hyp):
 s=SolverFor('QF_NRA');s.add(*hyp);assert s.check()==unsat
 print(tag,'unsat')
check('positive inverse',a>0,b>0,c>0,d>=0,u>=0,a+b/(u+c)+d<=0)
check('saturation',a>0,u>=0,v>u,c>0,u/(u+a)>=v/(v+a))
check('no universal slope',q>0,a!=b,q*a==q*b)
check('shell class',a>0,a*b+c==d,a*u+c==d,u!=b)
import sympy as S
Q,y,h,b,t=S.symbols('Q y h b t',positive=True)
G=1/(Q+S.Rational(1,4))+1/(16*(Q+1))
delta=S.Rational(16,17);r=S.Rational(65,68)
def same(x):
 assert S.cancel(x)==0
same(1/G-Q*delta-delta*(S.Rational(5,4)-r+(r-1)*(r-S.Rational(1,4))/(Q+r)))
same(S.diff(y+(1+b*b)/(2*b)*S.log((y-b)/(y+b)),y)-(1+y*y)/(y*y-b*b))
same(S.diff(h*S.atanh(y/h)-y,y)-y**2/(h**2-y**2))
same(S.diff(h**3*S.atanh(y/h)-h**2*y-y**3/3,y)-y**4/(h**2-y**2))
print('screened inverse, dispersion and moment primitives exact')
