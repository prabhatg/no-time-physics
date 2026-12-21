"""LAW-0380 two-arm triangular separation in finite velocity bins."""
from math import *
from scipy.integrate import quad
import numpy as np
phi=.02685443775
def phase(v,s,a):
 def arm(u):
  w=min(u,2-u)
  def V(z):return (1+a*exp(-s*z))/z
  return (V(1+.5*v*u-.003*w)-V(1+.5*v*u+.003*w))/.006
 return quad(arm,0,2,points=[1],epsabs=1e-11)[0]
def contrast(P):return (8*P[0]-9*P[1]+P[2])/7
for a in (0,.005,.00001):
 for blur in (0,.01,.5):
  Q=[];P=[]
  for s in [1,2,4]:
   k=.01*(-1 if s==2 else 1)
   p=np.array([1+k,1-k])/2
   Z=np.exp(1j*phi*np.array([phase(v,s,a) for v in (-.08,.08)]))
   # tag known before selection, symmetric independent misclassification
   W=np.array([[1-blur,blur],[blur,1-blur]])*p
   Q.append(np.angle(np.mean(W@Z/W.sum(axis=1)))/phi)
   P.append(np.angle(p@Z)/phi)
  if not blur:
   assert abs(contrast(Q))<1e-10 if not a else contrast(Q)>0
  print('injection, tag error, raw, standardized',a,blur,*['%.9f'%abs(contrast(v)) for v in (P,Q)])
# per one-year drift. independent reported marginals, unknown covariance
r=pi*137.036/3
print('mu/alpha slope, residual, sd bounds',*[round(t,4) for t in (r,-8-r,1.1*r-36,1.1*r+36)])
print('sigma drift from mu alone, units 1e-18/y',-8*4.5,36*4.5)
# separate count trials
for t,d in [(1,1),(1.04,1),(1,1.05),(1.04,1.05)]:
 print('mean duration echo reference',round(t*1e5),round(d*1e5),100000)
 for x in (t,d):print('range','%.6f %.6f'%(x*.996/1.004,x*1.004/.996))
print('return speed mimic',round(1/1.10,7),'delay in R units',.1)
print('Poisson delta relative sd',round(sqrt(2/100000),6))
print('thermal benchmark mass factors',round(2.281701e9/140000),round(1.04542e15/140000))
