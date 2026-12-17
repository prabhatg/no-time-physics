import plane as r
import start as s
import numpy as np
from ctypes import CDLL
evolve=CDLL('./cube.so').evolve
evolve.argtypes=r.evolve.argtypes
def more():
 return [(seed,512,.01,.04,4,1,48) for seed in [257,258]]
def cubes():
 return [(seed,n,.1,.4,5,amp,24) for seed,n,amp in [(256,48,1000),(256,64,1000),(257,48,1000),(257,64,1000),(256,48,1)]]
def run(job):
 i,(seed,n,k0,km,sub,amp,N)=job
 if i<17:return r.run(job)
 Y=.1
 dy,dp,impulse,_=s.seeds(N,k0,km,seed,amp,4,Y)
 loss=32*s.quad(lambda y:(3*s.H+s.gamma*y**6)*s.p(y),0,Y)[0]
 z=np.r_[Y+dy,np.sqrt(s.p(Y)**2-loss/16)+dp,0.,0.]
 pre=np.zeros((4096,19));t0=-s.quad(lambda x:1/s.p(x),Y,s.top)[0]
 cnt=s.march(N,k0,4,.04,12,t0,1.,z,s.DOP853.A.copy(),s.DOP853.B,pre,np.r_[impulse,np.zeros(N**3)])
 assert cnt>0
 q=z[:-2].reshape(2,N,N,N)
 for j in [1,2,3]:q=r.resample(q,n,axis=j)
 q=np.ascontiguousarray(q);log=np.zeros((401,15))
 evolve(n,2*np.pi/(n*k0),sub,400,q,log)
 assert np.isfinite(log).all()
 np.savez('run%d.npz'%i,q=q,log=log,pre=pre[cnt-1])
 return i
if __name__=='__main__':
 with r.ThreadPoolExecutor(3) as pool:
  for i in pool.map(run,enumerate(more()+cubes(),15)):print(i,flush=True)
