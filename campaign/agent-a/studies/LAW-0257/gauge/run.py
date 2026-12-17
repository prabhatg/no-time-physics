import ctypes as ct,numpy as np
from math import sqrt
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
solve=ct.CDLL('./response.so').solve
solve.argtypes=[ct.c_int]+[ct.c_double]*4+[P,P]
h=1500**2/(sqrt(3)*2.435e18*10.7819495619)
def response(n,sites,amp,field=1e-6,c=1,sigma=0,H=0,cap=.62):
 x=np.arange(n)*36/n
 p=np.zeros(n)
 for j in sites:
  d=abs((x-j*3+18)%36-18)/.9
  p[d<1]=amp*np.exp(1-1/(1-d[d<1]**2))
 z=np.r_[x*0,p,field+0*x,np.zeros(3*n+10)]
 log=np.zeros((9,18))
 steps=solve(n,c,sigma,cap,H,z,log)
 assert np.isfinite(log).all()
 norm=16*(field**2 or 1.)
 log[:,[1,2,12,13,14]]/=norm
 log[:,[3,4,16,17]]/=(field or 1.)
 return log
def jobs():
 for a in [.1,.4]:
  for n in [384,768,1536]:yield n,a,1e-6,1,0,0,.62
 for b,c,s,H,dt,a in [(1e-6,0,0,0,.62,.4),(0,1,0,0,.62,.4),(-1e-6,1,0,0,.62,.4),(1e-6,1,0,0,.62,-.4),(.01,1,0,0,.62,.4),(1e-6,1,.03,h,.62,.4),(1e-6,1,0,0,.31,.4),(1e-6,-1,0,0,.62,.4)]:
  yield 768,a,b,c,s,H,dt
def out(f,*vals):print(*['%.12g'%a for a in vals],file=f,flush=True)
with open('grid.log','w') as f:
 print('i side n amp B c sigma H cap t R Q X Y m4 trace K U D E dr dg work heat loss bx by',file=f)
 print('id n amp t deltaR deltaQ deltaX deltaM4 deltaTheta maxDr maxDg')
 for i,j in enumerate(jobs()):
  n,a,b,c,s,H,dt=j
  U,V=[response(n,u,a,b,c,s,H,dt) for u in [(0,1,4,6),(0,1,3,7)]]
  for side,log in enumerate([U,V]):
   for row in log:out(f,i,side,*j,*row)
  for t in [3,5,8]:
   out(None,i,n,a,t,*((V[t]-U[t])[[1,2,3,5,6]]),*np.maximum(U[t,11:13],V[t,11:13]))
