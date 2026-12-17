from scipy.integrate import DOP853,quad
from scipy.optimize import brentq
import numpy as np,ctypes as ct,sys
from math import pi,sqrt
from concurrent.futures import ThreadPoolExecutor
P=np.ctypeslib.ndpointer(float,flags="C_CONTIGUOUS")
march=ct.CDLL(sys.argv[1]).march
march.argtypes=[ct.c_int,ct.c_double,ct.c_int]+[ct.c_double]*4+[P]*5
mi=10.7819495619;v0=1180484.28888;H=1500**2/(sqrt(3)*2.435e18*mi)
gamma=mi**2/(64*pi*v0**2)
def p(y):return y*y*sqrt(2-y**4)/4
top=2**.25
I=2*quad(p,0,top,epsabs=1e-14,epsrel=1e-13)[0]
J=2*quad(lambda y:y**6*p(y),0,top,epsabs=1e-14,epsrel=1e-13)[0]
def seeds(n,k0,kmax,seed,amp,order,Y):
 r=np.random.default_rng(seed)
 modes=np.fft.fftfreq(n)*n
 wave=np.meshgrid(modes,modes,modes,indexing='ij')
 radius=np.sqrt(sum(t*t for t in wave))*k0
 k2=sum((n*k0/pi*np.sin(pi*t/n))**2*(1+int(order==4)*np.sin(pi*t/n)**2/3) for t in wave)
 t=-sqrt(8)/Y
 # Wigner covariance at a common time. Independent Hermitian Gaussian coordinates.
 def noise():
  z=np.zeros(radius.shape,complex)
  a=sorted(tuple(int(round(t[i])) for t in wave) for i in zip(*np.where((radius>0)&(radius<=kmax*1.00001))))
  for x in a:
   if x>tuple(-u for u in x):
    z[x]=complex(*r.standard_normal(2))/sqrt(2)
    z[tuple(-u for u in x)]=z[x].conjugate()
  return z
 k=np.sqrt(k2);k[0,0,0]=1
 norm=amp*mi/v0/np.sqrt(2*k*(2*pi/k0)**3)
 u=k*t
 F=(1-3j/u-3/u**2)*np.exp(-1j*u)
 dF=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*F)
 a,b=noise(),noise()
 def real(x):return np.fft.ifftn(x).real.flatten()*n**3
 delay=norm*(-3/(k**2*sqrt(8)))*a
 return real(norm*(F.real*a+F.imag*b)),real(norm*(dF.real*a+dF.imag*b)),real(-k2*delay)*32*I,real(delay)
def run(job):
 idx,(n,k0,km,seed,amp,order,cap,Y,damp,end)=job
 dy,dp,pred,delay=seeds(n,k0,km,seed,amp,order,Y)
 l=n**3
 init=32*quad(lambda y:(3*H+damp*gamma*y**6)*p(y),0,Y)[0]
 v=sqrt(p(Y)**2-init/16)
 z=np.r_[Y+dy,v+dp,0.,0.]
 log=np.zeros((4096,19));buf=np.r_[pred,np.zeros(l)]
 t0=-quad(lambda y:1/p(y),Y,top,epsabs=1.e-10)[0]
 count=march(n,k0,order,cap,end,t0,damp,z,DOP853.A.copy(),DOP853.B,log,buf)
 assert count>1 and np.isfinite(log).all(),(idx,count)
 a=log[:count];t,y,s,w,K,D,U,y4,Q,L,e,r,over,neg,lo,hi,cr,n2,hit=a.T
 def event(c):return t[c][0] if c.any() else -999.
 h=np.where(hit>0)[0][0]
 R=buf[l:]
 bal=e+D+Q+L
 trace=4*U+2*D-2*K
 row=[idx,n,k0,km,seed,amp,order,cap,Y,damp,end,t[h],y[h],delay.std(),pred.std(),r[h],e[h],over[h],np.corrcoef(R,pred)[0,1] if amp else 0,event(s>.25*abs(y)),event(neg>=.01),neg.max(),max(abs(bal-bal[0])),max(D),Q[-1],np.trapezoid(4-trace,t),np.trapezoid(y4,t),hi[-1],y[-1],s[-1],n2[-1]]
 return row,a,buf
def jobs():
 for n in [12,16,24,32]:
  for seed in [254,255,256]:yield n,.005,.02,seed,1,4,.08,.1,1,250
 for n,k0,kmax,amp,order,dt,Y,d in [(8,.005,.0,0,4,.045,.1,1),(16,.005,.02,1,4,.04,.1,1),(24,.005,.02,1,2,.08,.1,1),(24,.005,.02,1,4,.08,.06,1),(16,.005,.02,.1,4,.08,.1,1),(16,.005,.02,10,4,.08,.1,1),(16,.005,.02,1,4,.08,.1,0),(32,.0025,.02,1,4,.08,.1,1),(32,.005,.04,1,4,.08,.1,1)]:
  yield n,k0,kmax,254,amp,order,dt,Y,d,250
if __name__=='__main__':
 print('id n k0 km seed amp order dt Y damping end tImp yImp delay pred rms avg over corr t25 t1 neg balance grad heat traceArea centerArea ymax finalMean finalStd negativePower')
 with ThreadPoolExecutor(4) as pool,open('path.csv','w') as f,open('plane.csv','w') as g:
  print('id,t,y,sigma,p,K,D,U,y4,Q,L,e,rms,over,neg,lo,hi,corr,n2,event',file=f)
  print('id,x,y,pred,actual',file=g)
  for row,a,buf in pool.map(run,enumerate(jobs())):
   print(*['%.10g'%x for x in row],flush=True)
   i,n=row[:2]
   if i in [0,6,9,12,20]:
    for r in a:print(i,*['%.12g'%x for x in r],sep=',',file=f)
    for x in range(n):
     for y in range(n):print(i,x,y,*['%.10g'%u for u in buf.reshape(2,n,n,n)[:,x,y,0]],sep=',',file=g)
