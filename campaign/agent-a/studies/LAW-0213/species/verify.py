from z3 import Ints, Solver, unsat
import sympy as sy
import magnetic
from scan import *
from scipy.integrate import quad

# Exact differentiation in v = tanh H at fixed threshold a.
y,H,c,d,j,h=sy.symbols('y H c d j h')
u=1/(1-y**2)
def D(z):
 return (1-y*y)*sy.diff(z,y)+sy.diff(z,H)
f,g=parts(y,H,j,h)
T=j*y**3+h*y**5
for r in (D(charge(y,H,c,d))-2*(c*y*y+d*y**4),D(u*f)-T*D(u),D(u**2*g)-u*T*D(u)):
 assert sy.cancel(r)==0
print('SymPy charge, shear and first-moment primitives checked')
# Necessary count constraints in units of 1/3 of unfiltered coefficient.
p,n,s,t=Ints('p n s t')
def impossible(*x):
 solver=Solver()
 solver.add(*x)
 assert solver.check()==unsat
impossible(16+3*p+2*n==225,n==0)
impossible(16+3*p+2*n==225,n==1,p!=69)
impossible(p>=1,s>=0,2*s==4*p,s!=2*p)
impossible(p>=18,t>=0,4*6+12*t+6*p<66)
print('Z3 unsat: all fully charged for 75; one neutral pair and p != 69; free DOF match outside 2:1; asymptotic freedom with >=18 new triplet G')
# Independent numerical quadrature in invariant squared mass t.
data=magnetic.one(18,A('1.90506925658'))
k=float(pc(data))
T,M,F=0.,0.,0.
rows=[(0,1,0,0,0,0)]+data[-1]
for i,(a,u,_,_,j,h) in enumerate(rows):
 a,u,j,h=map(float,(a,u,j,h))
 def f(t):
  v=(1-a/t)**.5
  return j*v**3+h*v**5 if i else 1/3
 def integral(kernel):
  return quad(lambda t:f(t)*kernel(t),a,u,epsabs=1e-13,epsrel=1e-12)[0]
 T+=integral(lambda t:1)
 M+=integral(lambda t:t)
 F+=integral(lambda t:12*k**4/((t+k*k)*(t+4*k*k)))
for x,y in [(T,B),(M,data[2]),(F,B/20)]:assert abs(x-float(y))<1e-8
print('Numerical scipy quadrature T M F (abs tolerance 1e-8)',*(round(x,7) for x in (T,M,F)))
