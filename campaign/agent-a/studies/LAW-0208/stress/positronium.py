from flint import arb as A,ctx
from fractions import Fraction as F
ctx.prec=256
def report(tag,*args):
 assert all(v.rad()<A('1e-58') for v in args)
 print(tag,*[v.str(14,radius=False) for v in args])
alpha=1/A('137.036')
k=alpha/2
B=k*k
M=2-B
W=k**3/A.pi()
R=2*M*W
d=1/R
report('B M psi2 R d requiredRelativeAccuracy',B,M,W,R,d,B/(100*M))
for p in (0,5,6,8):
 E=(M*M+p*p).sqrt()
 T=2*E*E*d
 mass=R*T/(2*E)
 err=mass-E
 assert err.contains(0) and abs(err)<A('1e-68')
 report('P '+str(p)+' bare00 normalizedE',T,mass)
# Integrals of the normalized 1s state from the factorial moments.
norm=4*A.pi()*W*2/(2*k)**3
pot=-alpha*4*A.pi()*W/(2*k)**2
kin=k*k*norm
assert (norm-1).contains(0)
assert (kin+pot+B).contains(0) and (2*kin+pot).contains(0)
report('T V pressure omission',kin,pot,2*kin/3)
grid=[F(1,4),F(1),F(4)]
def arb(f):return A(f.numerator)/f.denominator
for n in range(3):
 nodes=grid[2-n:]
 def coeff(t,x):
  v=F(1)
  for i in nodes:
   if t!=i:v*=(x-i)/(t-i)
  return v
 def witness(x):
  return sum((1 if coeff(t,0)>0 else -1)*coeff(t,x)/t for t in nodes)
 limit=sum(abs(coeff(t,0))/t for t in nodes)
 assert witness(0)==limit and all(abs(x*witness(x))<=1 for x in grid)
 report('contacts '+str(n)+' maxAbsXi',(M*arb(limit)).sqrt())
 print('normalized polynomial values',*[str(witness(x)) for x in grid])
for x in grid:
 q=arb(x)*B/100
 report('x '+str(x)+' Q energyCoefficientAtXi1',q,-q/M)
