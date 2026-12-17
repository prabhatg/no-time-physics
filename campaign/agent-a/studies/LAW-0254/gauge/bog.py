import numpy as np
from scipy.integrate import solve_ivp
def run(n,kmax,maxStep):
 u,w=np.polynomial.legendre.leggauss(n)
 k=kmax*(u+1)/2
 W=kmax*w/2*k**3
 j=np.array([1.,-1.])[:,None,None]
 def rhs(t,x):
  y,p=x[:2]
  a,b=x[2:].reshape(2,2,2,n)
  return np.r_[p,y**3*(1-y**4)/4,(k*b).ravel(),(-(k+j*y**3*p)*a).ravel()]
 ic=np.broadcast_to(np.eye(2)[None,:,:,None],(2,2,2,n)).transpose(1,0,2,3).ravel()
 y=.2;p=np.sqrt(1-(1-y**4)**2)/4
 s=solve_ivp(rhs,[0,20],np.r_[y,p,ic],method='DOP853',atol=2e-13,rtol=2e-12,max_step=maxStep,t_eval=[11.60054314682,13.83028211,20])
 assert s.success
 for t,x in zip(s.t,s.y.T):
  a,b=x[2:].reshape(2,2,2,n)
  err=np.max(abs(a[:,0]*b[:,1]-a[:,1]*b[:,0]-1))
  occ=(np.sum(a*a+b*b,axis=1)-2)/4
  f=(10.7819495619/1500)**4/(2*np.pi**2)*(occ@W)
  assert err<1e-8
  print(n,kmax,maxStep,*['%.11g'%v for v in (t,err,*f,(f[0]-f[1])/sum(f))])
for kmax in [1,2,4]:
 for n,h in [(32,.08),(64,.04),(128,.02)]:run(n,kmax,h)
