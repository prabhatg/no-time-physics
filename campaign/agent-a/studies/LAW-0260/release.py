import numpy as np
from math import pi,exp,sqrt,log,tanh
from scipy.integrate import solve_ivp
from functools import lru_cache
M=2.435e18;f=sqrt(M*.938272);G0=1552498.707;gs=106.75;ell=9.906731731e-13
C=43/7*(10.75/gs)**(1/3)
mirror=3.044+8/7*(11/4)**(4/3)
def Fd(x):return 1/(exp(min(x,500))+1)
def widths(T,m,Q,h,c,tail,gg,spin=1,smooth=.02):
 # all widths relative to axion pair
 x=Q/m;p=3-2*ell*f/Q;z=T/m
 glu=4*(.08*p)**2/(9*pi*pi)
 if c<0:
  return glu+12*p*p*x*x*max(0,1-4*x*x)**1.5+12*h*h*x*x*max(0,1-x*x)**2
 # gg width is treated as a conditional seed. Not a high T EFT match.
 t=c*z
 glu*=gg+(1-gg)*max(0,1-4*t*t)**1.5
 s1=max(0,1-4*(x*x+t*t))
 diag=12*p*p*x*x*s1**1.5*tanh(.25/max(z,1e-30))
 u=x*x-1;d=u*u-4*t*t
 off=0
 if d>0 and h:
  lo=Fd(abs(u)/(2*max(z,1e-30)))
  hi=Fd((1+x*x)/(2*max(z,1e-30)))
  stim=(1-lo-hi) if u<0 else (lo-hi)
  off=12*h*h*x*x*sqrt(d)*min(1.,d/(smooth*u*u))**2*(abs(u)-2*t*t if u<0 else u+2*spin*t*t)*stim
 # exploratory additive scattering rate tail = width/(g^2 T)
 return glu+diag+off+tail*32*pi*h*h*x*x*z
@lru_cache(None)
def release(G=G0,Q=6000.,h=4*pi,c=.5,tail=0.,gg=1.,seed=0.,other=None,hm=0.,fine=0,exchange=-1.,spin=1,smooth=.02,save=None):
 m=sqrt(32)*G**2/f
 q=Q if other==None else other
 A=m**3/(32*pi*f*f);H=G*G/(sqrt(3)*M)
 T0=G*(30/(pi*pi*gs))**.25
 if exchange>=0:from bridge.hot import coeff
 def rhs(x,y,record=False):
  n,v,w,a=y[:4];R=exp(n);b=(1-seed)*exp(n-x)
  T=T0*max(v,0.)**.25/R;U=T0*max(w,0.)**.25/R
  V=widths(T,m,Q,h,c,tail,gg,spin,smooth)
  D=widths(U,m,q,hm,c,tail,gg,spin,smooth)
  tot=1+V+D
  dN=H*sqrt(max(b+v+w+a,1e-25))/(R*R*A*tot)
  if record:return T,U,V,D,dN
  def flux(t,q,u):
   if exchange<0 or t<=0:return 0.
   return t**3*coeff(q/t,'trip',exchange)/(A*tot*f*f)*(u/gs-a)
  l=flux(T,Q,v);r=flux(U,q,w)
  return np.array([dN,b*V/tot-l,b*D/tot-r,b/tot+l+r,b*dN])
 def jac(x,y):
  u=rhs(x,y)
  J=np.zeros((5,5))
  for j in range(4):
   yp=y.copy();d=max(abs(y[j]),1e-12)*1e-7
   yp[j]+=d
   J[:,j]=(rhs(x,yp)-u)/d
  return J
 sol=solve_ivp(rhs,(0,36),[0,seed,0,0,0],method='Radau',jac=jac,rtol=(1e-8 if fine else 2e-6),atol=(1e-14 if fine else 1e-12),max_step=(.05 if fine else .2))
 assert sol.success,sol.message
 n,v,w,a,I=sol.y[:,-1]
 # Continue in ln scale until total radiation temperature is 200 GeV.
 if exchange>=0:
  from bridge.hot import coeff
  def cool(N,y):
   v,w,a=y;T=T0*exp(-N)
   HN=H*sqrt(v+w+a)*exp(-2*N)
   def flux(u,q):
    t=T*max(u,1e-30)**.25
    return t**3*coeff(q/t,'trip',exchange)/(f*f*HN)*(u/gs-a)
   l=flux(v,Q);r=flux(w,q)
   return [-l,-r,l+r]
  end=log(T0*(v+w+a)**.25/200)
  assert n<end
  path=solve_ivp(cool,[n,end],[v,w,a],method='Radau',rtol=1e-8 if fine else 2e-6,atol=1e-14,max_step=.04 if fine else .1)
  assert path.success
  v,w,a=path.y[:,-1]
  if save:
   Y=np.c_[sol.y[:4],np.vstack([path.t,path.y])]
   np.savetxt(save,np.c_[Y.T, T0*Y[1]**.25*np.exp(-Y[0]),T0*Y[2]**.25*np.exp(-Y[0])],fmt='%.10g')
 r=v+w+a
 err=abs(r+(1-seed)*exp(n-36)-1-I)
 assert err<1e-5*max(r,1) and min(v,w,a)>0
 rec=np.array([rhs(x,y,True) for x,y in zip(sol.t,sol.y.T)])
 vis=v/r
 j=np.interp(log(2),sol.t,sol.y[0])
 return (vis,w/r,a/r,C*(w+a)/v,mirror*w/v+C*a/v,-log(v)/4,max(rec[:,0]),max(rec[:,1]),j,err, v,w,a)
