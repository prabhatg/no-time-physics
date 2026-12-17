import numpy as np
from scipy.special import erf,roots_legendre,spherical_jn,ndtr
from scipy.integrate import quad_vec
from math import pi,sqrt
from ctypes import CDLL,c_double,c_int
import sys
P=np.ctypeslib.ndpointer(float,flags="C_CONTIGUOUS")
calc=CDLL(sys.argv[1]).integrate
calc.argtypes=[c_int,c_int,c_int,c_double,P,P,P];calc.restype=None
def show(*s):
 print(*['%.10g'%w if not isinstance(w,str) else w for w in s],flush=True)
k,w=roots_legendre(100)
k=.0125+.0075*k;w*=.0075/k
t=180.;u=t*k;Y=sqrt(8)/t
W=15*spherical_jn(2,u)/u**2
dW=15*spherical_jn(2,u,True)/u**2-2*W/u
C=1.4059782510375e-5*sqrt(8)*k*t**3/1280
A=C*W;B=C*(3*W+u*dW)/t
s0,s1,s2=[sqrt(w@(A*A*k**(2*i))) for i in range(3)]
g=s1**2/s0/s2;rstar=sqrt(3)*s1/s2;sd=sqrt(1-g*g)
show('sigma012 g rstar',s0,s1,s2,g,rstar)
def integrand(x):
 a=np.array([1.,2.,3.]);q=(a-g*x)/sd
 F=(x**3-3*x)/2*(erf(sqrt(2.5)*x)+erf(sqrt(2.5)*x/2))+sqrt(2/(5*pi))*((31*x*x/4+8/5)*np.exp(-5*x*x/8)+(x*x/2-8/5)*np.exp(-2.5*x*x))
 tail=ndtr(-q)
 return np.array([tail,g*x*tail+sd/np.sqrt(2*pi)*np.exp(-q*q/2),x*tail])*F*np.exp(-x*x/2)/((2*pi)**2*rstar**3)
tot=quad_vec(integrand,0,14,epsabs=1e-24)[0]
profiles={'gt1':tot[:,0],'gt2':tot[:,1],'gt3':tot[:,2],'b1':tot[:,0]-tot[:,1],'b2':tot[:,1]-tot[:,2],'bg':[1.,0,0]}
for tag,(den,nu,x) in profiles.items():show('peaks',tag,den,nu/den,x/den,den*(2*pi/.005)**3)
radii=np.array([8,24,48,96,144,200,840])
cells=1161;times=t+np.arange(cells)*.5
def run(name,L,start=180,details=False):
 h=1/L;n=840*L;steps=(cells-1)*L
 den,nu,x=profiles[name]
 kern=w*A*((nu-g*x)/s0+(x-g*nu)*k*k/s2)/(den*sd**2)
 basis=np.sinc(np.outer((np.arange(n)+.5)*h,k)/pi)
 u=k*start
 W=15*spherical_jn(2,u)/u**2
 dW=15*spherical_jn(2,u,True)/u**2-2*W/u
 C=1.4059782510375e-5*sqrt(8)*k*start**3/1280
 init=np.array([sqrt(8)/start+basis@(kern*C*W),-sqrt(8)/start**2+basis@(kern*C*(3*W+u*dW)/start)])
 stat=np.zeros((cells,len(radii),10));path=np.zeros((steps+1,6))
 calc(n,L,steps,h,init,stat,path)
 assert np.isfinite(stat).all()
 y,p,edge,dy,dp,lap=path.T
 def first(q):return start+np.argmax(q)*.5/L if q.any() else -1
 peaks=np.where((p[1:]<=0)&(p[:-1]>0)&(y[1:]>1))[0]+1
 err=abs(stat[:,:,0]-stat[:1,:,0]-stat[:,:,5])
 show('run',name,L,start,y[0],p[0],first(y>1),first(y<0),len(peaks),max(y),min(y),err[:,-1].max(),err.max(),stat[-1,0,0],stat[-1,3,1])
 for j in peaks:
  s=stat[round(j/L)]
  excess=(s[0,0]-s[1,0])*27/26
  if start==180:show('breath',name,L,start+j*.5/L,y[j],edge[j],s[0,0],s[0,5],excess)
 if details:
  if len(peaks):
   j0=np.argmax(y>.25);j1=peaks[0]+np.argmax(y[peaks[0]:]<1)
   I=quad_vec(lambda z:z*z*sqrt(2-z**4)/4,.25,2**.25)[0]+quad_vec(lambda z:z*z*sqrt(2-z**4)/4,1,2**.25)[0]
   kappa=-lap[j0]/p[j0]
   show('front',name,L,start,kappa,32*kappa*I,1-(16*p[j1]**2+(1-y[j1]**4)**2))
  if start==180:
   for b,e in zip(peaks,peaks[1:]):
    R=8*L;dt=.5/L
    scale=16*R*R*dt/((R**3/3)*h*h)
    modes=np.real(np.fft.fft(dp[b:e])*np.fft.fft(dy[b:e]).conj())*scale/(e-b)
    omega=abs(np.fft.fftfreq(e-b,dt)*2*pi)
    show('flow',name,L,t+b*dt,sum(modes),sum(modes[omega>=1]),stat[round(e/L),0,5]-stat[round(b/L),0,5])
 return stat
sol={}
with open('history.csv','w') as f:
 print('name,L,t,R,E,P,K,D,U,influx,min,max,edge,pedge',file=f)
 for L in [2,4,8]:
  for name in profiles:
   if name=='bg' and L!=4:continue
   sol[name,L]=run(name,L,details=L>=4)
   for i in range(0,cells,20):
    for j in [0,3,5]:
     print(name,L,times[i],radii[j],*['%.9g'%x for x in sol[name,L][i,j]],sep=',',file=f)
for L in [2,4,8]:
 for j in [0,2,3,4,5]:
  weight=4*pi*radii[j]**3/3
  f=weight*tot[0,0]
  es=sol['bg',4][:,j,:2]*(1-f)
  for name in ['b1','b2','gt3']:es=es+sol[name,L][:,j,:2]*weight*profiles[name][0]
  wbar=es[:,1]/es[:,0]
  show('mix',L,radii[j],f,*[np.mean(wbar[i:i+100]) for i in range(400,1101,100)],max(wbar))

run("gt3",12,details=True)
for start in [120,150,210]:
 for name in ["gt1","gt2","gt3"]:run(name,4,start,True)
