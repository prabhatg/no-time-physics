from atom import *
from z3 import Reals,SolverFor,unsat
import sympy as S
x,y,t,u,v=Reals('x y t u v')
s=SolverFor('QF_NRA')
s.add(x>0,(2*x+2.5)*x>=2*(1+x)**2)
assert s.check()==unsat
s=SolverFor('QF_NRA')
s.add(t>=0,u>=0,v>=0, (1-u*u)*6964**2==t,
      (1-v*v)*10538**2==t,75000*u>=9*3597,75000*v<=11*3591)
assert s.check()==unsat
print('wave bound and equal mass unsat')
x,a=S.symbols('x a',positive=True)
P=1+x+x*x/2
f=((1+a*x)*S.exp((1-a)*x)-P)/(a*a*x*x)
assert S.simplify(S.diff(f*x*x*S.exp(-x),x)+x*S.exp(-a*x)-x*x*S.exp(-x)/(2*a*a))==0
r=S.diff(P**2*S.exp(-x)-P*(1+a*x)*S.exp(-a*x),x)
p=(1+2*x+x*x-x**4/4)*S.exp(-x)
q1=(1+(1+a-a*a)*x+(a-a*a)*x*x-a*a*x**3/2)*S.exp(-a*x)
assert S.simplify(r-p+q1)==0
print('inhomogeneous Coulomb equation and integrated kernel exact')
for j,M in [(3,A('3.465148541816','1e-11')),(4,A('358.3356635204','1e-9'))]:
 for s in ('6.964','10.538'):
  v=(1-4*M*M/A(s)**2).sqrt() if A(s)>2*M else A(0)
  pr('R had proxy '+str(j)+' '+s,15*v/2)
for k,x in [('prior',m/electron),('three+3',A('6781.126530958','1e-8')),('three+4',A('701245.399891','1e-5'))]:
 r={'prior':8,'three+3':8,'three+4':9}[k]
 # ∫ J/t^(3/2) ≤ 4 r/sqrt(a) for the new complete multiplets
 # keep old tower as ∫J/t ≤ Z or smaller.
 bound=4*alpha*electron*(4*r/(2*x*electron*Z)+1/A(2).sqrt())
 pr('new wave fraction upper '+k,bound)
 assert bound<A('.01')
