import ctypes as ct,numpy as np
from math import pi,sqrt
from scipy.integrate import quad
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL('./sim.so').solve
f.argtypes=[ct.c_int]+[ct.c_double]*6+[P]*3
f.restype=ct.c_int
G=1500.;mi=10.7819495619;v0=1180484.28888;H=G**2/(sqrt(3)*2.435e18*mi)
y0=.1
def p(y):return y*y*sqrt(2-y**4)/4
start=-quad(lambda y:1/p(y),y0,2**.25,epsabs=1.e-10)[0]
p0=sqrt(p(y0)**2-6*H*quad(p,0,y0)[0])
def init(n,k0,m,seed,c):
 r=np.random.default_rng(seed)
 k=k0*np.arange(1,m+1)
 assert 2*m<n
 def noise():
  return r.standard_normal((nbase,2))[:m]@np.array([1,1j])/sqrt(2)
 def wave(a):return np.fft.irfft(np.r_[0j,a/sqrt(2)],n=n,norm='forward')
 nbase=512
 t=-sqrt(8)/y0
 u=k*t
 F=(1-3j/u-3/u**2)*np.exp(-1j*u)
 dF=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*F)
 a,b=noise(),noise()
 norm=mi/(2*pi*v0)*np.sqrt((k**2-(k-k0)**2)/2)
 y=y0+wave(norm*(F.real*a+F.imag*b))
 v=p0+wave(norm*(dF.real*a+dF.imag*b))
 def gauge():
  phase=2*pi*r.random(nbase)[:m]
  scale=(mi/G)**2*np.sqrt((k**4-(k-k0)**4)/(512*pi**2))
  return wave(scale*np.exp(1j*phase))
 bx,by,ex,ey=[gauge() for i in range(4)]
 U=c*y**4/4
 return np.r_[y,v,bx,by,ex+U*bx,ey+U*by,np.zeros(10)]
def run(i,n,k0,m,seed,c,sigma,cap,end):
 z=init(n,k0,m,seed,c);log=np.zeros((4096,29));events=np.zeros((66,n))
 cnt=f(n,k0,c,sigma,cap,start,end,z,log,events)
 assert cnt>1 and np.isfinite(log).all()
 rows=log[:cnt]
 t,q,s,lo,hi,U,K,D,R,T,plus,minus,loss,Q,W,L,I,J,peak,err,gwerr,E,G0,steps=rows[:,:24].T
 def first(mask):return t[mask][0] if mask.any() else -999.
 def when(mask):return events[1:65:2][mask].min() if np.any(mask) else -999.
 mask=t>=end-100
 yt,vt,bx,by,dx,dy=z[:-10].reshape(6,n)
 A=c*yt**4/4
 gauge=np.array([bx,by,dx-A*bx,dy-A*by])
 def uv(x):
  powers=np.abs(np.fft.rfft(x,axis=-1))**2
  powers[...,1:-1]*=2
  return powers[...,n//4:].sum()/powers.sum()
 row=[i,n,k0,m,seed,c,sigma,cap,end,first((t>0)&(s>.25*np.abs(q))),when(events[2:65:2]>0),when(events[2:65:2]<0),
      *(np.mean(events[0]>=j) for j in (1,2,3)),max(events[0]),np.max(plus[t>10]),np.max(minus[t>10]),
      np.mean(T[mask]),np.mean(abs(T[mask])),np.mean(D[mask]),np.mean(K[mask]),np.mean(R[mask]),T[-1],R[-1],Q[-1],W[-1],peak[-1],G0[-1],err[-1],gwerr[-1]/G0[-1],uv(vt),uv(gauge),steps[-1],*events[65,:7]]
 line=' '.join('%.10g'%x for x in row)
 np.savez('case%d.npz'%i,events=events,rows=rows,z=z)
 return line
if __name__=='__main__':
 print('id n k0 m seed c sigma cap end t25 positive negative one two three maxhits maxplus maxminus tr absTr grad kinetic avgR finalTrace finalR heat work peak G0 err gaugeErr velUV radUV steps t025 j curvature y025 up down loss')
 jobs=[(1024,.005,160,255,1,0,.21,1000),(2048,.005,160,255,1,0,.21,1000)]
 jobs.extend([(3072,.005,160,255,1,0,.245,1000),
  (1024,.005,160,255,1,0,.105,1000),
  (1024,.005,160,256,1,0,.21,1000),
  (1024,.005,160,255,0,0,.21,1000),
  (1024,.005,160,255,1,.03,.21,1000),
  (1024,.005,320,255,1,0,.21,1000),
  (1024,.005,4,255,1,0,.21,1000),
  (512,.01,80,255,1,0,.21,1000)])
 from concurrent.futures import ThreadPoolExecutor
 with ThreadPoolExecutor(max_workers=2) as pool:
  lines=list(pool.map(lambda j:run(*j),[(i,*job) for i,job in enumerate(jobs)]))
 for s in lines:print(s)
