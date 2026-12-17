# Reuse fixed kernels. Capture final lattice to diagnose aliasing.
import run,threading
import numpy as np
local=threading.local()
raw=run.march
def intercept(n,*args):
 count=raw(n,*args)
 z=args[6]
 a=np.fft.fftfreq(n)*n
 k2=a[:,None,None]**2+a[None,:,None]**2+a[None,None,:]**2
 info=[]
 for t in range(2):
  wave=z[t*n**3:(t+1)*n**3].reshape(n,n,n)
  P=abs(np.fft.fftn(wave))**2
  info.append(P[k2>(n/4)**2].sum()/P[k2>0].sum())
 local.info=info
 return count
run.march=intercept
from follow import task
def hold(pair):
 r,_=task(pair)
 return r[:16]+r[-5:]+local.info
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as pool:
 for row in pool.map(hold,enumerate([(24,.004,.028,i,1,4,.08,.08,1,330) for i in range(300,308)]+[(n,.005,.02,254,1,4,.08,.1,1,330) for n in [16,24,32]])):
  print(*['%.10g'%x for x in row],flush=True)
