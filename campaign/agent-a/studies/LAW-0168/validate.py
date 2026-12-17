"""Second score implementation. Reconstruct all decisions from replayed histories on disk."""
import os,base64,zlib
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.stats import binomtest
rows=np.loadtxt("desi.txt",usecols=range(1,7))
z,m,s,h,t,c=rows.T
cov=np.array([[s*s,c*t*s],[c*t*s,t*t]]).transpose(2,0,1)
def calc(grid,j,r):
 x=1+grid
 e=np.sqrt(.3*x**3+9e-5*x**4+j)
 inv=cumulative_trapezoid(1/e,grid,initial=0,axis=-1)
 f=(e*inv)[...,r::r]
 proj=np.stack((np.ones_like(f),-f),axis=-1)
 den=np.einsum('...bi,bij,...bj->...b',proj,cov,proj)
 return np.sum((m-h*f)**2/den,axis=-1)
raw=zlib.decompress(base64.b64decode(Path('membrane.b64').read_bytes()))
target=np.unpackbits(np.frombuffer(raw,dtype=np.uint8)).reshape(18,9,32768)
for line,flags in zip([s for s in open('membrane.log') if s[0].isdigit()],target,strict=True):
 ns,bs,rs=line.split()[:3]
 r=int(rs);b=.69991/{'0.69991':1,'0.0069991':100,'6.9991e-06':100000}[bs]
 path=Path(os.environ['LAW_RAW'])/f'm{ns}-{b}-{r}.npz'
 with np.load(path) as ar:
  J=ar['history'];S=ar['score']
 assert np.min(J)>0 and np.min(np.diff(J,axis=1))>=-1e-13
 grid=np.r_[0,np.concatenate([np.geomspace(1+a,1+d,r+1)[1:]-1 for a,d in zip(np.r_[0,z],z)])]
 C=calc(grid,.69991,r)
 for start in range(0,len(J),256):
  L=J[start:start+256]
  A=calc(grid,L,r)
  assert np.max(abs(A-S[start:start+256]))<1e-9
  B=(L[:,0]>=.6)&(L[:,0]<=.8)
  bits=[L.min(axis=1)>0,B,A<=C,A<=12,B&(A<=C),abs(A-C)<=.01,
    (L[:,r]>L[:,0])&(L[:,r]>L[:,3*r]),A<C-.01,A>C+.01]
  assert np.array_equal(bits,flags[:,start:start+256])
 k=int(flags[4].sum())
 lo,hi=binomtest(k,32768).proportion_ci()
 print(ns,bs,r,k,'%.7f %.7f'%(lo,hi))
