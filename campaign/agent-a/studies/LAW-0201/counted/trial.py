from mesh import *
import ctypes as ct,sys
lib=ct.CDLL(sys.argv[1])
t=10**11
for key,k,d,s in cases():
 n=len(k)
 v,u=np.linalg.eigh(k/d);x=np.sqrt(v)
 def proposal(v):
  a=(u*v)@u.T
  return np.ascontiguousarray(np.rint((a+a.T)*(t/2)),dtype='int64')
 R=proposal(x);U=proposal(1/x)
 err=np.zeros(2,dtype='int64')
 lib.test(n,ct.c_longlong(d),*(ct.c_void_p(a.ctypes.data) for a in (k,R,U,err)))
 assert 2*n*int(err.sum())<t//10**6
 high=isqrt(n)+1
 g=k@s-d*s
 assert np.max(abs(g))<=10**7
 a=int(np.trace(R));b=int(R.diagonal()@s)*4*d-sum(int(x)*int(y) for x,y in zip(g,U.diagonal()))
 for flag,y,z in [(0,F(a,t),F(high,10**6)),(1,F(b,t*4*d),F(4*d*high+isqrt(sum(int(i)**2 for i in g))+1,4*d*10**6))]:
  def tick(y):return (y*10**6).__floor__()
  print(*key,flag,tick(y-z),-tick(-y-z),flush=True)
