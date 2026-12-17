from z3 import *
a,b,c,d,x,y,z,k,p,r,m=Reals('a b c d x y z k p r m')
def check(tag,*hyp):
 s=SolverFor('QF_NRA')
 s.add(*hyp)
 assert s.check()==unsat
 print(tag,'unsat')
check('source uniqueness',b>0,2*b*x+c==a,2*b*y+c==a,x!=y)
check('mass subtraction',a+b==c,p>0, (a+b-c)*p!=0)
check('spectral support',p*p==1+x*x,r*r==1+y*y,p>0,r>0,(p-r)**2>(x-y)**2)
check('one photon odd intermediate permitted',-(-a)!=a)
check('two costs',a!=b,x!=y,a*(x-y)==k,b*(x-y)==k)
check('finite longitudinal current',x!=y,(x-y)*z==a-b,(x-y)*(z+k)!=a-b+k*(x-y))
import sympy as S
t,h,u,Q,M,A,B,E,F,w=S.symbols('t h u Q M A B E F w')
def ident(z):assert S.cancel(z)==0,z
ident((4/(1-t*t)-Q)*(1-t*t)-Q*(t*t-(1-4/Q)))
ident((2*h+M)**2-M*(M+4*h)-4*h**2)
ident((E-A)**-1*(F-A)**-1-((E-A)**-1-(F-A)**-1)/(F-E))
ident(-1/(E-A)**2-1/(E+A)**2-2/(E*E-A*A)+4*E**2/(E*E-A*A)**2)
ident(2*(E+F)*((A-B)/(E**2-F**2))*(E-F)-2*(A-B))
ident(2*(A+B+2-Q)-4*((A+1)+(B+1)-Q)/2)
print('exact cut change, endpoint, partial fractions, stress and vertex reduction')
