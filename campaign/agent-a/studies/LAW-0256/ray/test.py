import numpy as np, ctypes as ct
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
f=ct.CDLL('./plane.so').plane
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f.argtypes=[ct.c_int]*2+[ct.c_double]*2+[P]*3
f.restype=None
def force(y):return y**3*(1-y**4)/4
def lap(y,h):
 return np.array([(-2*w[2]+32*w[1]-30*w[0])/(12*h*h) for w in (y[:,0],y[0,:])])
def run(n,tag,acc,shell=0):
 h=32/n;dt=h/12
 t=np.arange(16*int(round(1/dt))+1)*dt
 x=np.arange(n+1)*h
 b=.35 if tag=='shift' else .25
 k=np.array([.009,-.003] if tag=='saddle' else [.006,.004])
 v=np.sqrt((.99945-(1-b**4)**2)/16)
 r=2*np.pi/64*np.array([6 if tag=='twin' else 2,2])
 Z=(np.cos(r[:,None]*x)-1)/r[:,None]**2
 y=b+v*(k[0]*Z[0,:,None]+k[1]*Z[1,None,:])
 p=v+(force(b)-v*sum(k))*(y-b)/v+v*(acc-k@k)*(Z[0,:,None]+Z[1,None,:])/2
 if shell:
  a=(np.hypot(x[:,None],x)-5)/1.25
  p+=shell*np.exp(1-1/np.maximum(1-a*a,1e-12))
 sign=-1 if tag=='reverse' else 1
 p*=sign;y*=sign
 K=-lap(y,h)/p[0,0]
 Q=K@K
 A=-sum(lap(p,h))/p[0,0]+Q-sum(K)*(force(b)/v-sum(K))
 def march(ds,steps):
  out=np.zeros((steps+1,4))
  f(n+1,steps,ds,h,y,p,out)
  return out
 a=march(dt,len(t)-1); rev=march(-dt,1)
 def th(row):return -row[2]/row[1]
 slope=(th(a[1])-th(rev[1]))/(2*dt)
 theta=th(a[round(.5/dt)])
 drift=a[-1,3]-a[0,3]
 curve=CubicHermiteSpline(t,sign*a[:,0],sign*a[:,1])
 hit=np.flatnonzero((sign*a[:-1,0]>1)&(sign*a[1:,0]<=1))
 if not hit.size:
  print(tag,shell,n,'MISS')
  return
 j=hit[0];tc=brentq(lambda s:curve(s)-1,t[j],t[j+1])
 loss=.99945-16*curve(tc,1)**2
 vals=[acc,shell,*K,A,slope,slope+Q-A,theta,drift,tc,loss]
 def free(s):return sum(K/(1+s*K))
 for m in [0,1]:
  def ode(s,z):return [z[1],force(z[0])-(free(s)+m*A*s)*z[1]]
  sol=solve_ivp(ode,(0,16),(b,v),events=lambda t,z:z[0]-1,method='DOP853',rtol=1.e-12,atol=1.e-12)
  L=.99945-16*sol.y_events[0][1,1]**2
  vals.extend([free(.5)+m*A*.5-theta,L,(L-loss)/max(.001,abs(loss))])
 print(n,tag,*['%.10g'%v for v in vals])
print('N tag targetA shell kx ky A slope residual theta05 drift crossing loss free05 freeLoss freeError corr05 corrLoss corrError')
for n in [64,128]:
 for tag in ['peak','saddle','twin','shift','reverse']:
  for a in [-.0003,.0003]:
   run(n,tag,a)
 for a in [-.0002,0,.0002]:run(n,'peak',0,a)
