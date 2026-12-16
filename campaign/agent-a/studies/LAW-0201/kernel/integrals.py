from flint import arb as A,acb as C,ctx
from functools import lru_cache
ctx.prec=155
@lru_cache(None)
def integral(L,j,q=None):
 # p=j/4. u=1+x^2/(1-x)^4
 def f(x,an):
  y=1-x
  a=y**4+x*x
  c=y**4+x*x/(L*L)
  w=2*x*x*(1+x)*y**(j-5)/a.sqrt(analytic=an)/c.pow(C(j)/4,analytic=an)
  if q is None:return w
  return w*y**4/(a+A(q)*y**4/4)
 z=C.integral(f,0,1,rel_tol=1e-26,abs_tol=1e-26)
 assert z.imag.contains(0) and z.real.rad()<A('1e-17')
 return z.real
def lo(x):return int((x*10**9).lower().floor().unique_fmpz())
def out(x):
 assert -lo(-x)-lo(x)==1
 return lo(x)
def gates(x):
 assert abs(x-1)<A('.01') or abs(x-1)>A('.01')
 return int(abs(x-1)<A('.01'))
def norm(L,j):
 k=integral(L,j,'0')/(16*A.pi()**2)
 n=round(float(4/k));assert abs(4/k-n)<.5
 return n,k
def calc():
 print('L,j,N,I0,M0,B0,e2,carryE2,invG,Dinf,electric,carry')
 for j in [5,6,8]:
  n0,_=norm(16,j)
  for L in [8,16,64]:
   n,k=norm(L,j)
   m=integral(L,j)
   e=1/(2*n*k);carry=1/(2*n0*k)
   inv=n*m/A.pi();contact=2*A.pi()**2/(n*m)
   assert (inv*contact-2*A.pi()).contains(0)
   print(L,j,n,*(out(z) for z in [16*A.pi()**2*k,m,k,e,carry,inv,contact]),gates(8*e),gates(8*carry),sep=',',flush=True)
if __name__=='__main__':calc()
