import numpy as np
from scipy.fft import dctn
from scipy.integrate import solve_ivp
def transfer(y,p,h):
 n=len(y)-1
 k=np.arange(n+1)*np.pi/n
 lap=-4*np.sin(k/2)**2*(1+np.sin(k/2)**2/3)/h**2
 D=(lap[:,None]+lap).ravel()
 def spectrum(x):
  a=dctn(x-x[0,0],type=1)/n**2
  a[[0,-1],:]*=.5;a[:,[0,-1]]*=.5
  return a.ravel()
 B=spectrum(y);C=spectrum(p)
 ids=abs(B)+abs(C)>1e-12
 L=D[ids]
 def f(t,z):
  b,q,u,v=z[:4]
  r,s=z[4:].reshape(2,-1)
  return np.r_[q,force(b),v,force(u)+L@r,s,(.25*b*b*(3-7*b**4)+L)*r]
 z0=np.r_[y[0,0],p[0,0],y[0,0],p[0,0],B[ids],C[ids]]
 sol=solve_ivp(f,(0,16),z0,events=lambda t,z:z[2]-1,method='DOP853',rtol=2e-10,atol=1e-12)
 return .99945-16*sol.y_events[0][1,3]**2
src=open('test.py').read().split("print('N tag")[0]
exec(src.split(' sign=-1')[0]+' return transfer(y,p,h)\n')
for s in open('test.log').readlines()[-13:]:
 w=s.split();L=run(128,w[1],float(w[2]),float(w[3]));actual=float(w[12])
 print(*w[:4],'%.9g %.9g'%(L,L/actual-1))
