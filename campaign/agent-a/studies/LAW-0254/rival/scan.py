"""Physical vacuum oscillator scan. DOP853 transfers all momenta and channels together."""
from math import sin, cos, pi, sqrt, acos
import numpy as np
from scipy.integrate import solve_ivp
ks=np.array([0,.01,.05,.1,.2,.3,.4,.5,.6,.8,1.])
def run(r,e,step):
 s=sqrt(e)
 def rhs(t,state):
  y=(1-s*cos(t))**.25
  u=min(1.,max(0.,(y-.5)*10))
  g=r*u**3*(10+u*(-15+6*u))
  f=1-g+g*y**3
  fp=3*y*y*g+r*300*u*u*(1-u)**2*(y**3-1)
  W=f/y**3
  We=(3*f-y*fp)*cos(t)/(8*s*y**7)
  curvature=((7*y**6-3*y*y)*f+y**3*(1-y**4)*fp)/(4*f**3)
  h=ks*s*sin(t)/(4*W)
  omega=np.array([ks**2+curvature,ks**2+h,ks**2-h])
  d=np.empty_like(state)
  d[:3]=W,W*sin(t)**2,We
  a=state[3:].reshape(2,2,3,-1)
  b=d[3:].reshape(a.shape)
  b[0]=a[1]*W
  b[1]=-omega*a[0]*W
  return d
 x=np.zeros((2,2,3,len(ks)))
 x[0,0]=x[1,1]=1
 y=np.r_[0.,0.,0.,x.ravel()]
 splits=[pi/2,2*pi,5*pi/2]
 if r:
  for v in [.5,.6]:
   if s>1-v**4:
    a=acos((1-v**4)/s)
    splits.extend([2*pi-a,2*pi+a])
 splits.sort()
 for a,b in zip(splits,splits[1:]):
  sol=solve_ivp(rhs,[a,b],y,method='DOP853',rtol=1e-11,atol=1e-13,max_step=step)
  assert sol.success
  y=sol.y[:,-1]
 P,J,Pe=y[:3]
 (a,b),(c,d)=y[3:].reshape(x.shape)
 tr=a+d
 det=a*d-b*c
 shear=b[0,0]+2*e*Pe
 mu=np.arccosh(np.maximum(1,abs(tr)/2))/P
 for i,k in enumerate(ks):
  print(*('%.11g'%v for v in (r,e,step,k,P,2*J/P-1,Pe,2*e*Pe*J,shear,*tr[:,i],*mu[:,i],max(abs(det[:,i]-1)))))
 return tr,mu,det,shear
print('r e step k P w Pe slope shear_error trS trPlus trMinus muS muPlus muMinus det_error')
for r in [0,1]:
 for e in [.5,.75,.8,.9,.95,.99,.999]:
  a=run(r,e,.08)
  b=run(r,e,.04)
  assert np.max(abs(a[0]-b[0])/(1+abs(b[0])))<1e-5
