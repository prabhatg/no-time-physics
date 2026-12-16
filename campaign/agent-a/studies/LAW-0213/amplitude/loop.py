import numpy as np
def level(n):
 x,w=np.polynomial.legendre.leggauss(n)
 return (x+1)/2,w/2
def value(w,m,L,n,method):
 u,W=level(n)
 u=u[:,None]
 v,V=level(n)
 W=W[:,None]*V*u*(1-u)
 a=u*v;b=u-a
 x=a+b*w;y=b+a*w;C=a*x+b*y
 D=16*w**2-(16*w-8)*(x+y)+8*w*C+8*x*y
 S=4*(x*x+y*y)-8*C-6*(x+y)*C+3*C*C
 if method==0:
  A=C+(1-u)*m*m;B=C+(1-u)*L*L
  r=np.log1p((B-A)/A)/(B-A)
  J=(1/A-1/B)**2
  H=-2*(1/A+1/B-2*r)
  K=-6*(2-(A+B)*r)
  return np.array([np.sum(W*(D*J+10*w*H)),np.sum(W*((D+S)*J+(10*w-6-9*(x+y)+9*C)*H+3*K))])
 # Direct integration in the photon sharing fraction
 val=np.zeros(2)
 for z,t in zip(*level(n)):
  for mass,k in [(m*m,1),(L*L,1),(m*m*z+L*L*(1-z),-2)]:
   d=C+(1-u)*mass
   val+=k*t*np.array([np.sum(W*(D/d**2-20*w/d)),np.sum(W*((D+S)/d**2-2*(10*w-6-9*(x+y)+9*C)/d-18*np.log(d)))])
 return val
if __name__=='__main__':
 for m,L in [(.5,4),(.5,8),(.25,4)]:
  for n in (32,64,128):
   print('mass cutoff nodes',m,L,n)
   first=value(0,m,L,n,0)
   for w in (0,.5,.8):
    dirs=[value(t,m,L,n,0) for t in [w,-w]]
    raw=sum(dirs)
    shift=raw-2*first
    error=max(abs(sum(value(t,m,L,n,1) for t in [w,-w])-raw)/np.maximum(1,abs(raw)))
    print('w Dirac scalar subD subS uncrossed-odd-D S independent relative',w,*(f'{x:.8f}' for x in [*raw,*shift,*(dirs[0]-dirs[1]),error]))
    if n==128:
     assert error<1e-6
     if w: assert min(abs(shift))>1e-3 and min(abs(dirs[0]-dirs[1]))>1e-3
