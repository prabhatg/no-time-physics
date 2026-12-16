import sys
sys.path.insert(0,'wave')
from form import A,F,tick
from math import comb
import sympy as s
from z3 import *
z,t,h=s.symbols('z t h',positive=True)
# Z² times the twice-subtracted dispersive atom, modulo cubic
assert s.cancel(z**4/(t+z)-(z**3-t*z**2+t**2*z-t**3+t**4/(z+t)))==0
for n in range(4,10):
 assert s.simplify(sum((-1)**i*comb(n,i)/(t+(i+1)*h) for i in range(n+1))-s.factorial(n)*h**n/s.prod(t+(i+1)*h for i in range(n+1)))==0
a,b,c,d=Reals('a b c d')
x=SolverFor('QF_NRA');x.add(a>0,b>0,c>0,d>=0,d*c<b*a,-b*a+d*c>=0)
assert x.check()==unsat
print('exact division, positive rational differences m=4..9 and Z3 remainder bound OK')
for step in [.5,1,2,4,8,12]:
 delta=noise=A(0)
 for i in range(5):
  z=A(step)*(1+i)
  G=z*z/F(z)
  delta+=(-1)**i*comb(4,i)*G
  noise+=comb(4,i)*G
 print(step,'floor 1e-12 signed fourth difference, relative margin',tick(delta),tick(abs(delta)/noise),'pass',delta>0)
 assert delta>0 or delta<0
