from plane import *
def fresh():
 return [(seed,384,.01,.04,4,1,48) for seed in (260,261)]
def predict(job):
 i,(seed,n,k0,km,sub,amp,N)=job
 start,pre=launch(seed,k0,km,amp,N)
 q=np.ascontiguousarray(start)
 lam=pre[5]/16/start[0].var()
 for mode in [0,1]:
  a=q.copy();out=np.zeros((1801,7))
  mean=c.CDLL('./mean.so').solve
  mean.argtypes=[P,c.c_int,c.c_double,c.c_double,P]
  mean(a,N*N,lam*mode,pre[5]*(1-mode),out)
  assert np.isfinite(out).all()
  np.savez(f'pred{i}_{mode}.npz',a=out,lam=mode*lam)
 return i
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:
  js=list(enumerate(fresh(),22))
  for i in pool.map(run,js):print(i,flush=True)
  for i in pool.map(predict,[(i,j) for i,j in enumerate(jobs()) if i in [2,4,6,8]]+js):print(i,flush=True)
