"""All comparisons against a matched grid. No optimizer. Bits are committed per realization."""
import hashlib,sys,os
from pathlib import Path
import numpy as np
import paths as p
Z,M,SM,H,SH,C=np.loadtxt('desi.txt',usecols=range(1,7)).T
def score(z,y):
 # D array in increasing redshift. Dimensionless transverse distance, trapezoid.
 r=(len(z)-1)//6
 assert np.max(abs(z[r::r]-Z))<1e-12
 E=np.sqrt(p.matter(z)[:,None]+y)
 X=np.zeros(E.shape[1]);stat=0
 for i in range(6):
  b=r*(i+1)
  X+=np.trapezoid(1/E[b-r:b+1],z[b-r:b+1],axis=0)
  F=E[b]*X
  stat+=(M[i]-F*H[i])**2/(SM[i]**2+(F*SH[i])**2-2*C[i]*F*SM[i]*SH[i])
 return stat
def run(model,index,level):
 z,Y=p.generate(model,index,level)
 r=(len(z)-1)//6
 finite=np.isfinite(Y)
 assert not np.isinf(Y).any()
 ok=((Y+p.matter(z)[:,None])>0).all(axis=0)
 assert np.all(finite[:,ok])
 base=score(z,np.full((len(z),1),p.D0))[0]
 s=np.full(p.N,np.inf);s[ok]=score(z,Y[:,ok])
 assert np.all(np.isfinite(s[ok]))
 d,l,h=Y[[0,r,3*r]]
 high=(d>=.6)&(d<=.8)&ok
 switch=(l>d)&(l>h)&(d>0)&(h>0)
 pass0=s<=base
 wide=s<=12
 strict=switch & (Y[:3*r+1]>0).all(axis=0)
 flags=[ok,high,pass0,wide,high&pass0,high&wide,ok&switch,high&switch,high&pass0&switch,ok&strict,switch]
 bits=np.packbits(np.stack(flags),axis=1)
 if os.getenv('LAW_RAW'):
  folder=Path(os.environ['LAW_RAW']);folder.mkdir(parents=True,exist_ok=True)
  np.savez_compressed(folder/f'{model}-{index}-{r}.npz',decisions=bits,scores=s,D=d,mid=l,early=h)
 print(model,index,r,'%.6f'%base,*[int(np.sum(k)) for k in flags],hashlib.sha256(bits.tobytes()).hexdigest(),flush=True)
if __name__=='__main__':
 print('model amplitude subdivisions flatScore alive target beat under12 targetBeat target12 liveSwitch targetSwitch triple liveStrict switchBefore sha256')
 for model in range(3):
  for index in range(4):
   for level in range(2):run(model,index,level)
