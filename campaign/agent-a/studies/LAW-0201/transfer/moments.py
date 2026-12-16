"""Separate complex-ball integration of the oscillator measure and work."""
from flint import acb,arb as A,ctx
from itertools import combinations_with_replacement
ctx.prec=135

def ticks(t):return int((10**10*t).floor().unique_fmpz())
def I(L,j,k=None):
 def f(z,analytic):
  q=1-z*z
  p=(1+q)*(1+q*q)
  u=q**4+L*L*z*z*p
  h=8*L**3*z*z*q**(j-5)*p.sqrt(analytic=analytic)/u.sqrt(analytic=analytic)
  return h if k is None else h*q**4/(u+q**4*k/4)
 y=acb.integral(f,0,1,rel_tol=1e-18,abs_tol=1e-18)
 assert y.imag.contains(0) and y.real>0
 return y.real

def run(L,j):
 Z=I(L,j,0)/(8*A.pi()**2)
 C=2*A.pi()**2/I(L,j)
 for target in [8,4]:
  n=round(float(target/Z))
  assert abs(target/Z-n)<A(1)/2
  print('sum',L,j,target,n,ticks(Z),ticks(1/(n*Z)),ticks(C/n),flush=True)
 for W in [8,16,32]:
  a=2*A.pi()/W
  k2=[(2*(a*n/2).sin()/a)**2 for n in range(W//2+1)]
  work=[A(0),A(0)]
  for p in combinations_with_replacement(range(W//2+1),3):
   if p[2]==0:continue
   den=sum(k2[i] for i in p)
   inv=8*A.pi()**2/(den*I(L,j,den))
   assert inv>C
   mult=[0,1,3,6][len(set(p))]*2**sum(0<i<W//2 for i in p)
   for r in (1,2):
    work[r-1]+=mult*inv*sum(1-(a*i*r).cos() for i in p)/3
  for target in [8,4]:
   n=round(float(target/Z))
   print('work',L,j,target,W,*(ticks(x/(n*(2*A.pi())**3)) for x in work),flush=True)
if __name__=='__main__':
 for L in [8,16,64]:
  for j in [5,6,8]:run(L,j)
