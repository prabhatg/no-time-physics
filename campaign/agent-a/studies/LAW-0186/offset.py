"""Exploratory elimination of a common additive line energy. No priors from photon data."""
import sys,numpy as np
from pathlib import Path
np.seterr(invalid='ignore',divide='ignore')
def invert(E):
 a,b=E[...,1]-E[...,0],E[...,2]-E[...,0]
 u=np.cosh(a)-1;v=np.cosh(b)-1;p=np.sinh(a);q=np.sinh(b)
 t=(X[0]*v-X[1]*u)/(X[1]*p-X[0]*q)
 M=np.arctanh(np.where((t>=0)&(t<1)&(b>a)&(a>0),t,np.nan))
 return np.stack([M,E[...,0]-M,np.sqrt(2*(np.cosh(M+a)-np.cosh(M))/X[0])],axis=-1)
for L,T in [(8,12),(12,12),(16,12),(12,20)]:
 X=(4*np.sin(np.pi*np.array([[1,1,0],[1,2,3]])/L)**2).sum(1)
 for c in [1.,1.2]:
  a=np.arccosh(1+(.04+c*c*np.r_[0,X])*.5)+.125
  assert max(abs(invert(a)-[2*np.arcsinh(.1),.125,c]))<1e-10
 for start in [0,1]:
  f=Path(sys.argv[1])/f'{L}-{T}-{start}.charge'
  r=np.loadtxt(f).reshape(-1,16,2,3,T//2+1).mean(1)
  for lag in [1,2,3]:
   def calc(d):
    v=(d[...,lag-1]+d[...,lag+1])/(2*d[...,lag])
    return invert(np.arccosh(v))
   y=calc(r.mean(0));z=calc((r.sum(0)-r)/(len(r)-1));se=np.sqrt(len(r)-1)*z.std(0)
   print(L,T,start,lag,'M line speed, standard and tilted',*['%.6g(%.2g)'%(a,b) for a,b in zip(y.flat,se.flat)])
