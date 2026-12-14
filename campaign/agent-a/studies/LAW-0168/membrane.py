"""Coupled first-hit histories under the reference cone law, no per-path fit."""
import hashlib,os,zlib,base64
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.integrate import solve_ivp
from paths import grid,D0,N,matter
from score import score
a0=1/1100
def reference(v=1.,feedback=0.,init=D0):
 def rhs(a,y):
  m,j,k,x,L,E4=y
  e=1/np.sqrt(.00009+.3*a+(init-feedback*L)*a**4)
  dx=4*np.pi*k*e*v**3
  return a**4*e,m*e,2*j*e,dx,4*E4/a**5,a**4*dx*np.exp(-x)
 sol=solve_ivp(rhs,[a0,1],np.zeros(6),method='DOP853',rtol=1e-12,atol=1e-22,dense_output=True)
 assert sol.success
 return sol
def ensemble(sectors,sol):
 rng=np.random.Generator(np.random.PCG64(168000+sectors))
 x,mean,heat=sol.y[3:,-1]
 p=-np.expm1(-x)
 assert abs(p-mean-heat)<1e-11
 a=np.linspace(a0,1,65537)
 invert=PchipInterpolator(-np.expm1(-sol.sol(a)[3]),a)
 counts=rng.binomial(sectors,p,N)
 losses=[];r=128
 ages=1/(1+grid(r)[::-1])
 for lo in range(0,N,512):
  ids=np.repeat(np.arange(512),counts[lo:lo+512])
  t=invert(p*rng.random(len(ids)))
  assert np.all((t>a0)&(t<=1))
  binid=ids*len(ages)+np.searchsorted(ages,t)
  def hist(w):
   return np.bincount(binid,weights=w,minlength=512*len(ages)).reshape(512,-1).cumsum(1)
  lost=(hist(None)-hist(t**4)/ages**4)/sectors
  losses.append(lost[:,::-1].T)
 L=np.concatenate(losses,axis=1)
 assert np.min(L)>-1e-14 and np.max(np.diff(L,axis=0))<1e-13
 print('sectors',sectors,'seed',168000+sectors,'hits',counts.sum(),'untouched',np.sum(counts==0),
       'mean loss %.9f rms %.9f'%(L[0].mean(),L[0].std()))
 for b in (D0,D0/100,D0/100000):
  C=D0+b*mean
  for r in (8,32,128):
   z=grid(r)
   y=C-b*L[::128//r]
   base=score(z,np.full((len(z),1),D0))[0]
   alive=(y+matter(z)[:,None]>0).all(0)
   assert alive.all()
   s=score(z,y)
   band=(y[0]>=.6)&(y[0]<=.8)
   peak=(y[0]>0)&(y[3*r]>0)&(y[r]>y[0])&(y[r]>y[3*r])
   assert not peak.any()
   flags=[alive,band,s<=base,s<=12,band&(s<=base),abs(s-base)<=.01,peak,s<base-.01,s>base+.01]
   bit=np.packbits(np.stack(flags),axis=1).tobytes()
   records.append(bit)
   print(sectors,'%.8g'%b,r,'%.9f'%C,*map(np.count_nonzero,flags),
         '%.8g %.8g %.8g'%tuple(np.quantile(s-base,[.05,.50,.95])),hashlib.sha256(bit).hexdigest())
   if os.environ.get('LAW_RAW'):
    np.savez_compressed(Path(os.environ['LAW_RAW'])/f'm{sectors}-{b}-{r}.npz',score=s,d0=y[0],counts=counts)
if __name__=='__main__':
 records=[]
 sol=reference()
 print('x_now loss_now heat_now',' '.join('%.10f'%v for v in sol.y[3:,-1]))
 print('N b r initial live band beat under12 bandBeat tie peak better01 worse01 delta05 delta50 delta95 sha')
 for n in (1,4096):ensemble(n,sol)
 raw=b''.join(records);out=Path('membrane.b64')
 if out.exists():assert zlib.decompress(base64.b64decode(out.read_bytes()))==raw
 else:out.write_bytes(base64.encodebytes(zlib.compress(raw,9)))
