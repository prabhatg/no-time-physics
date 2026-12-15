from flint import arb as A,ctx
from z3 import Real, SolverFor, unsat
import sympy as s
ctx.prec=220
def show(name,*v):
 print(name,*[x.str(7) for x in v])
T=A('1.03188e-4');H=A('2.2e-18')*A('6.582119569e-16')
R=A('1e-18');pi=A.pi()
def rem(y): return (-y).exp()*(1+y+y*y/2)
assert rem(A('8.4059'))>A('.01')>rem(A('8.4060'))
chi=1/A(6)-9*(A(3).zeta()/pi**2)**2/(4*pi**2/30)
C=24/(36*pi**4*55000*chi)
show('chi/T^2, linearized chemical C',chi,C)
for b,gate in [('.0069991','.0007'),('.0000069991','.00002')]:
 d=A(b)/(4096*A('1e-6')); w=4*R/(3*d)
 E=(2/w)*A('2.701')*T
 one=(768*pi*E*H/T**2).sqrt()
 mean=(64*pi*E*A('2.701')*T*H/(A(3).zeta()*T**3/pi**2)).sqrt()
 show('d,1-v,hard_eV,one(mean),one(Bose),lambda99',d,w,E,mean,one,one*(100*A('8.4059').union(A('8.4060'))).sqrt())
 for l in ['0',gate,'.02']:
  z=A(l);r=(z/one)**2
  escaped=1-(-r*H/(w*T)).exp()
  show('lambda,G22/H,prob_hit_before_1/T,unhit_.01H^-1,residual_tag_.01H^-1,Gchem/H,C_needed99',
       z,r,escaped,(-r/100).exp(),rem(r/100),C*z**3*T/H,*([100*A(100).log()*H/(z**3*T)] if z>0 else []))
  assert escaped<A('1e-6')
  if l==gate: assert (-r/100).exp()>A('.95')
  if l=='.02': assert rem(r/100)<A('.01')
u,t=s.symbols('u t',positive=True)
assert s.simplify(s.integrate(2*u/(1+u*t)**3,(u,0,1))/(1+t)-(1+t)**-3)==0
print('Gamma recursion exact')
v=Real('v');x=Real('x');y=Real('y')
for name,clauses in [('beam lead',[v>=0,v<1,x>0,(1-v)*x<=0]),
 ('cascade mean',[3*x==3+2*x,x!=3]),('energy split',[x>=0,x<=1,y==x*x+(1-x)**2,2*y<1])]:
 solver=SolverFor('QF_NRA')
 solver.add(*clauses)
 ans=solver.check()
 print(name,ans)
 assert ans==unsat
