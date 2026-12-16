# Independent direct-angle evaluation. Share only the inherited line evaluator.
from forward import excess,alpha,A
import numpy as np
from scipy.integrate import quad
for z in [0,4]:
 def inner(x):
  top=2*np.log((1+x)/(1-x))
  def f(y):
   l=np.exp(-y)
   return (2-(l-(1-x)**2*(1-l)/(4*x)))/(1+z*l)
  return quad(f,0,top,epsabs=1e-11)[0]/x
 print('hard integral',z,round(quad(inner,0,1,epsabs=1e-10,epsrel=1e-10)[0],10))
for n in [48,96]:
 c,w=np.polynomial.legendre.leggauss(n)
 vals=np.zeros(3)
 for l,h in zip([-13,-4,-1,.4,1.1,4,10],[ -4,-1,.4,1.1,4,10,18]):
  for k,dk in zip(np.exp((l+h+c*(h-l))/2),w*(h-l)/2):
   Y=float(excess(A(float(k))))
   for i,p in enumerate([0,.75,4/3]):
    e=np.hypot(1,p)
    r=np.sqrt(1+p*p+k*k+2*p*k*c)
    t=(k+2*p*c)/(r+e)
    F=2-1/(e*r)-(1+(1+p*p+p*k*c)/(e*r))*t*t/2
    vals[i]+=2*float(alpha)**2*dk*Y*(2+Y)/k**2*sum(w*F*F*(1-1/(1+4*t*t)**2)/t)
 print(n,*(round(u*1e7,6) for u in vals))
 assert all(lo<x*1e7<hi for lo,x,hi in zip([3.86,2.94,2.47],vals,[3.99,3.39,2.88]))
