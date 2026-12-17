import core, contextlib,io
from core import F,x,poly,moment,factorial
from z3 import *
q,r,k,s=Reals('q r k s')
h=SolverFor('QF_NRA')
h.add(k==q/2, 2*(k*k/2+q*q/8)-k*k/2!=3*q*q/8)
assert h.check()==unsat
print('volume shift exact')
def compare(a):
 f=1+a*(1-x*x)/2
 g=poly(x*x*f*(1-x*x)**2)
 c=moment(g,1)/moment(g)
 rho=poly(4*x*x*f*(1-x*x)**2*(x*x-c))
 assert moment(rho)==0 and moment(rho,1)>0
 with contextlib.redirect_stdout(io.StringIO()):
  p=core.radial(a,1);m=core.radial(a,-1)
 scale=1/(a*a*p[1])
 diffs=[[i-j for i,j in zip(u,v)] for u,v in zip(p[2:5],m[2:5])]
 for j in range(1,20):
  A,C,w=[moment(p,j) for p in diffs]
  d=2*j+1
  F0=w+p[5]-m[5]
  tr=-(A+3*C)/d-F0/(d*d)
  expected=-2*j*j*moment(rho,j-1)/d
  assert tr/2==expected
 for z in [a,F(1),F(2)]:
  v=F(0);b=F(0)
  for j in range(1,20):
   weight=scale*(-1)**j*z**(2*j)*moment(rho,j-1)/factorial(2*j)
   v+=weight*(-2*j*j)/F(2*j+1)
   b+=weight*(-3*j)
  err=scale*sum(map(abs,rho))*2*z**40/factorial(38)+F(1,10**20)
  assert abs(v)>err and abs(v+b)>err
  assert abs(v+b)-err>F(1,100) or abs(v+b)+err<F(1,100)
  print('1/a, kR, relative, product, product misses, error',int(1/a),z,'%.9g %.9g'%(v,v+b),int(abs(v+b)>F(1,100)),'%.1g'%err)
for i in (2,8,32,128,512):compare(F(1,i))
