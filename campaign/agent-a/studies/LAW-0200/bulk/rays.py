from mesh import stencil,emit,A
import numpy as np,sys
from scipy.optimize import brentq
for W in [8,16,32]:
 L=4*W;a=2*np.pi/W
 data=[stencil(W,L,i,1) for i in range(L)]
 f,d,_=np.array(data,float).T
 def cube(v,w):return v[:,None,None]+v[None,:,None]+w
 x=np.sqrt(1+cube(f,f))
 for n in [2,3]:
  for p in [1,2]:
   q=4*p;ks=2*np.sin(a*p/2)/a
   g=np.roll(f,-q);t=(g-f)/ks
   y=np.sqrt(1+cube(g,g if n==3 else f))
   s=x+y;S=s*s;V=(L*a)**3
   for v in range(2 if n==2 else 1):
    if v:
     j2=d**2
     C=np.sum(j2/(4*x**3))
    else:
     j2=(t[:,None,None]-t[None,:,None])**2/2
     C=np.sum(t[:,None,None]*(1/x-1/y))/(2*ks)
    R=j2/(2*x*y*s)
    M=C-R.sum()+.00235164*a*a*n*ks**2*np.sum(1/x)
    def diff(z):return M-z*np.sum(R/(S-z))
    z=brentq(diff,0,S.min()*(1-1e-10))
    print(W,n,p,v,round(z*10**8))
    if 'mesh' in sys.argv:
     h=2*A.pi()/W
     for u in (h*h,2*(h*p/2).sin()/h):emit(u)
     for u in data:
      emit(u[0]);emit(u[1])
