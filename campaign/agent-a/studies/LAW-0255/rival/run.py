"""Homogeneous tower and radiation label control. z=mI t. No assigned visible heat in tower."""
from math import sqrt
import numpy as np
from scipy.integrate import solve_ivp,quad
def run(g,L,start,tol):
 t0=-quad(lambda y:4/(y*y*sqrt(2-y**4)),start,2**.25,epsabs=1e-10,epsrel=1e-11)[0]
 p=start**2*sqrt(2-start**4)/4
 def memory(y,p,Y):
  return Y if L else y**3*p
 def rhs(t,Z):
  y,p,Y,B=Z
  A=memory(y,p,Y)
  return [p,y**3*((1-y**4)/4-g*A),L*(y**3*p-Y),32*g*A**2]
 initial=[start,p,0.,0.]
 def event(t,Z):
  return Z[3]+(16*g*Z[2]**2/L if L else 0)-.99
 sol=solve_ivp(rhs,[t0,150],initial,method='LSODA' if L else 'DOP853',
               rtol=tol,atol=tol*1.e-3,max_step=.25,events=event,dense_output=True)
 assert sol.success
 a=sol.t_events[0]
 y,p,Y,B=sol.y
 K=16*p*p;U=(1-y**4)**2;mem=16*g*Y*Y/L if L else 0*Y
 T=B+mem
 press=-mem
 err=max(abs(1-K-U-T))
 assert err<2e-6
 trace=4*U-2*K+T-3*press
 times=np.arange(-15,151,.05)
 states=sol.sol(times)
 return [g,L,start,tol,t0,a[0] if len(a) else -999,len(sol.t),min(y),max(y),T[-1],press[-1],trace[-1],max(mem),err], states
print('gamma Lambda y0 tol t0 first99 steps min_y max_y tower150 pressure150 trace150 max_storage err ref_dy ref_dQ')
for t in [1e-8,2e-10]:
 for y0 in [.05,.025]:
  ref=None
  for L in [0,1,10,100,1000,-1]:
   vals,h=run(.3 if L>=0 else 0,abs(L),y0,t)
   if L==0:ref=h
   yy,pp,Y,B=h
   Q=B+(16*vals[0]*Y**2/abs(L) if L else 0)
   print(*('%.11g'%x for x in [*vals,np.max(abs(yy-ref[0])),np.max(abs(Q-ref[3]))]),flush=True)
