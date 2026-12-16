from model import *
import numpy as np
M,G,R,c0,W,m0,m1=inputs()
def line(z):
 t=z*electron**2
 total=A(0)
 for a,u,c,d in R:
  if t<a*A('1e-20'):
   total+=moment((a,u,c,d))*t*A(1).union(a/(a+t))
  else:
   total+=at0(a,u,c,d)-value(-t,(a,u,c,d))
 delta=total/Z
 return 1/(z*(1-delta))-c0*electron**2
def angular(z,w):
 a=(1+w)/2;b=1-a
 one=2/(z+np.sqrt(z*z+4*z))
 theta=np.arctan(np.sqrt(b/a))
 two=(theta-np.arcsin(np.sqrt(z*b/(z+4*a))))/(2*z*np.sqrt(a*b))
 D=2+(8-16*w-4*z)*one+(16*w*w+8*w*z+2*z*z-8*z)*two
 S=2*(w+(1-w)*z*one)+2*z*one+(8*z-z*z)*two
 return np.array([D,D+S])
out=[]
for n,l,h in [(16,-38,36),(32,-46,43)]:
 X,Wg=np.polynomial.legendre.leggauss(n)
 x=(X[:,None]+1)/2+np.arange(l,h)
 z=np.exp(x).ravel()
 weight=(Wg[:,None]*np.ones(h-l)/2).ravel()
 # Exact binary z regarded as quadrature points
 P=np.array([float(line(A(float(v))+.25)-line(A(float(v))+16)) for v in z])
 Q=15.75/((z+.25)*(z+16))
 results=[]
 for w in [0,.5,.8]:
  F=(angular(z,w)+angular(z,-w))*z*z*weight
  base=F@(Q*Q)
  new=F@(P*P)
  print(n,w,'Maxwell, projected, rel percent',*[round(v,10) for v in (*base,*new,*(100*(new/base-1)))])
  results.append(np.r_[base,new])
  ref=[[12.94758602,33.71120587],[28.07762165,49.34454875],[61.27775697,83.71177959]][[0,.5,.8].index(w)]
  assert np.max(abs(base/ref-1))<1e-6
 out.append(np.array(results))
assert np.max(abs(out[0]/out[1]-1))<1e-6
