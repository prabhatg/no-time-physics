from flint import arb as A,acb as C,ctx
from functools import lru_cache
ctx.prec=128
def lo(x,p=10**10):return int((x*p).lower().floor().unique_fmpz())
def hi(x,p=10**10):return -lo(-x,p)
def tick(x):
 l=lo(x);assert hi(x)==l+1
 return l
def gate(x):
 assert abs(x-1)<A('.01') or abs(x-1)>A('.01')
 return int(abs(x-1)<A('.01'))
@lru_cache(None)
def val(t,k):
 d=A(1)/(t*t)
 Q=A(k)/16
 if not k:
  return d.expint(2)/(8*A.pi()**2*d),d.expint(1)/(8*A.pi()**2)
 def H(j):
  def f(v,an):
   u=v*(1-v)
   s=d*(1+Q*u)
   if not s.real>0:return C('nan')
   if j==0:return s.expint(1)
   x=s.expint(2)/d
   if j==1:return x
   if j==2:return (1-2*v)**2*x
   return -u*s.expint(1)
  r=C.integral(f,0,1,rel_tol=1e-25,abs_tol=1e-25)
  assert r.imag.contains(0) and r.real.rad()<A('1e-17')
  return r.real/(8*A.pi()**2)
 z,a,s,dq=map(H,range(4))
 a0,z0=val(t,0)
 b=a0-2*a-Q*z/2
 sb=(s+a0)/2-a-Q*z/4
 assert a>0 and z>0 and s>0 and dq<0 and (b+a-2*Q*dq).contains(0)
 return a,b,z,s,sb
def N(t):
 a,z=val(t,0)
 n=round(float(8/z));assert abs(n-8/z)<A('.5')
 return n
if __name__=='__main__':
 print('t,N,A0,Z0,invG,e2,carry,passElectric,passCarry',flush=True)
 for t in [1,2,4,8,16]:
  n=N(t);a0,z0=val(t,0)
  e=1/(n*z0);c=1/(N(4)*z0)
  print(t,n,*(tick(x) for x in (a0,z0,n*4*A.pi()*a0,e,c)),gate(8*e),gate(8*c),sep=',',flush=True)
 print('t,16Q,A,B,Z,As,Bs,A/A0,B/A,Bs/As,passA,passRatio,passScalar',flush=True)
 for t in [1,2,4,8,16]:
  for k in [1,4,16,64,1024*t*t]:
   a,b,z,s,sb=val(t,k)
   a0,z0=val(t,0)
   assert -b>a and a<a0 and z<z0
   if k==1024*t*t:assert z*k/16>2*a0
   print(t,k,*(tick(x) for x in [a,b,z,s,sb,a/a0,b/a,sb/s]),gate(a/a0),gate(-b/a),gate(-sb/s),sep=',',flush=True)
