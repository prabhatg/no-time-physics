"""Independent axial grid, symmetry-reduced triples. No pole inputs used."""
from flint import arb as A,ctx
from itertools import combinations_with_replacement
from z3 import Reals, SolverFor, unsat
ctx.prec=140
a=A.pi()/8
n=32
def grid(i):
 t=A.pi()*i/n
 u=(t/2).sin()**2
 g=(2+a.cosh())/(1-2*u/3)
 y=(g-2).acosh()
 f=y*y/a**2-1
 d=2*y*g*t.sin()/(a*(3-2*u)*y.sinh())
 return f,d,u**4/a**2,2*u**3*t.sin()/a
jets=list(map(grid,range(n+1)))
def speed(h):
 dat=[(f+h*m,(d+h*r)**2,1 if i%32==0 else 2) for i,(f,d,m,r) in enumerate(jets)]
 K=H=A(0)
 for i,j,k in combinations_with_replacement(range(n+1),3):
  x,r,p=dat[i];y,s,q=dat[j];z,t,l=dat[k]
  D=1+x+y+z
  mult=1 if i==k else 3 if i==j or j==k else 6
  v=mult*p*q*l/(D*D*D.sqrt())
  K+=v*(r+s+t)
  H+=v*(r*s+s*t+t*r)/D
 return (5*H/(4*K)).sqrt()
for j in range(16):
 h=A(2*j+1)/32+A(0,1)/32
 v=speed(h)
 assert v<A('.99')
 print(j,'of 16 below .99')
for k in [30185,30195]:
 v=speed(A(k)/10000)
 print('match',k,v.str(10))
 assert (v<1 if k==30185 else v>1)
for i,(f,d,t,r) in enumerate(jets):
 # At eta=1+u the coefficients of 10000*d^2 - 4*103^2*(1+f) are positive.
 F=1+f+t;D=d+r
 c0=D**2*10000-4*103**2*F
 c1=20000*D*r-4*103**2*t
 if c0>0 and c1>0:
  print('index',i,'speed >1.03, all eta >=1')
  break
else:raise AssertionError
u,b,c,d,s,v=Reals('u b c d s v')
solver=SolverFor('QF_NRA')
solver.add(u>=0,b>0,c>0,d>=0,s>0,v>=0,
           (10000*v**2-103**2)*4*s==b+c*u+d*u**2,100*v<=103)
assert solver.check()==unsat
print('quadratic tail check unsat')
