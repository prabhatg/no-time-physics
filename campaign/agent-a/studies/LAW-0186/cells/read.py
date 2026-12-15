import numpy as np
from scipy.special import logsumexp
a=np.loadtxt('cell.dat').reshape(6,32,-1)
for s in a:
 def calc(x):
  z=x[:,3];w=np.exp(-z-logsumexp(-z))
  return np.r_[1/sum(w*w),w@x[:,4:],w@x[:,4]-x[:,4].mean(),(np.log(len(w))-logsumexp(-z))/(6*s[0,0]**3)]
 y=calc(s)
 e=np.std([calc(np.delete(s,np.s_[i:i+4],axis=0)) for i in range(0,len(s),4)],axis=0)*np.sqrt(7)
 print(s[0,:2].astype(int),'ESS W density x y z t sea-shift free-energy')
 print(' '.join(f'{v:.6f}({e:.2g})' for v,e in zip(y,e)))
