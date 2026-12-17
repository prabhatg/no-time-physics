import numpy as np
from scipy.special import roots_legendre
from scipy.interpolate import PchipInterpolator
from scipy.integrate import solve_ivp
from math import sqrt
u=1500**2/(sqrt(3)*2.435e18*5e-12)
for n,cut,step in [(128,1e-6,.005),(256,1e-8,.002),(512,1e-8,.001),(512,1e-10,.001)]:
 nodes,w=roots_legendre(n)
 c=np.cos(np.pi*(nodes+1)/2)
 s=np.sin(np.pi*(nodes+1)/2)**2
 z=np.linspace(-11,-.000001,6001)
 e=-np.expm1(z*np.log(10))
 r=w*(1-np.sqrt(e[:,None])*c)**(-.75)
 K=PchipInterpolator(z,e*(r@s)/r.sum(1))
 def read(q):
  b,Y,V=q
  h=(sqrt(V*V+(1+Y)*(4*b+Y*Y/(u*u)))-V)/(2*(1+Y))
  k=K(np.log10(1-b))
  return h,k
 def rhs(N,q):
  b,Y,V=q
  h,k=read(q)
  return [-6*k,V/h,(4*b-6*k-Y/u**2)/h-3*V]
 def end(N,q):
  h,_=read(q)
  return q[1]/(2*u**2)-h*h
 end.terminal=True
 S=solve_ivp(rhs,[0,2],[1-cut,4*u*u,0],method='DOP853',events=end,max_step=step,rtol=1e-9,atol=1e-11)
 assert S.success and S.status==1
 q=S.y[:,-1]
 h,k=read(q)
 print(n,cut,step,'N E Y W h w',*['%.10g'%x for x in [S.t[-1],*q,h,(2*k/q[0]-1)]])
