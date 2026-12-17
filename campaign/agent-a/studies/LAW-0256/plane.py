import numpy as np,ctypes as c
from scipy.integrate import quad,DOP853
from scipy.signal import resample
from math import pi,sqrt
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
march=c.CDLL('./initial.so').march
march.argtypes=[c.c_int,c.c_double,c.c_int]+[c.c_double]*4+[P]*5
evolve=c.CDLL('./area.so').evolve
evolve.argtypes=[c.c_int,c.c_double,c.c_int,c.c_int,P,P]
mi=10.7819495619;v0=1180484.28888;H=1500**2/(sqrt(3)*2.435e18*mi)
gamma=mi**2/(64*pi*v0**2)
def p(y):return y*y*sqrt(2-y**4)/4
def launch(seed,k0,km,amp,N):
 # Covariance per two-dimensional k-space cell = (mi/2πv0)^2 k² dlnk dφ/(2π)
 Y=.1;t=-sqrt(8)/Y
 y=np.zeros((2,N,N),complex)
 rng=np.random.default_rng(seed)
 for d in range(1,1+int(np.ceil((km/k0)**2))):
  for i in range(int(sqrt(d))+1):
   for j in range(-int(sqrt(d)),int(sqrt(d))+1):
    if i*i+j*j!=d or (not i and j<0) or sqrt(d)*k0>km+1.e-12:continue
    k=k0*sqrt(d);u=k*t
    f=(1-3j/u-3/u**2)*np.exp(-1j*u)
    df=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*f)
    a,b=rng.standard_normal((2,2))@np.array([1,1j])/sqrt(2)
    r=amp*mi*k0/(2*pi*v0*sqrt(2*pi))
    y[:,i,j]=r*np.array([f.real*a+f.imag*b,df.real*a+df.imag*b])
    y[:,-i,-j]=y[:,i,j].conj()
 dy,dp=np.fft.ifft2(y,norm='forward').real
 loss=32*quad(lambda x:(3*H+gamma*x**6)*p(x),0,Y)[0]
 state=np.r_[Y+dy.ravel(),sqrt(p(Y)**2-loss/16)+dp.ravel(),0.,0.]
 t0=-quad(lambda x:1/p(x),Y,2**.25)[0]
 log=np.zeros((4096,19));buf=np.zeros(2*N*N)
 cnt=march(N,k0,4,.08,200,t0,1.,state,DOP853.A.copy(),DOP853.B,log,buf)
 assert cnt>0 and log[cnt-1,0]==200
 return state[:-2].reshape(2,N,N),log[cnt-1]
def run(job):
 i,(seed,n,k0,km,sub,amp,N)=job
 start,pre=launch(seed,k0,km,amp,N)
 q=np.ascontiguousarray(resample(resample(start,n,axis=1),n,axis=2))
 log=np.zeros((1801,15))
 dx=2*pi/(n*k0)
 evolve(n,dx,sub,len(log)-1,q,log)
 assert np.isfinite(log).all()
 np.savez('run%d.npz'%i,q=q,log=log,pre=pre)
 return i
def jobs():
 for seed in [256,257,258,259]:
  for n in ([192,320,448] if seed==256 else [256,384]): yield seed,n,.01,.04,4,1,48
 for j in [(320,.01,.04,8,1,48),(320,.01,.08,4,1,48),(320,.01,.04,4,1,80),(384,.005,.04,4,1,64),(640,.005,.04,4,1,64),(96,.01,.04,4,0,48)]:
  yield (256,*j)
if __name__=='__main__':
 import sys
 with ThreadPoolExecutor(3) as pool:
  for i in pool.map(run,[(i,j) for i,j in enumerate(jobs()) if str(i) in sys.argv or len(sys.argv)==1]):print(i,flush=True)
