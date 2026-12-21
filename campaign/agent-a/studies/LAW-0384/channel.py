"""Fresh, independent null-leg and explicit order tests. See holdout.md."""
from readers import prepare,estimate,hosts,times,sprinkle,lib
from math import sqrt,pi,comb
import numpy as np
from scipy.integrate import quad
from numpy.polynomial import Polynomial
from concurrent.futures import ProcessPoolExecutor
import os

def oracle():
 for k in range(12):
  r=32
  a=hosts[k%3]
  X=sprinkle(np.random.default_rng(k),a,r)
  P=np.array([[.3+i*.06,0.,0.,0.] for i in range(9)])
  Y=np.vstack([P,X])
  def before(a,b):
   dt=b[:,None,0]-a[None,:,0]
   return (dt>0)&(dt**2>((b[:,None,1:]-a[None,:,1:])**2).sum(2))
  early=X[~before(X,X).any(1)]
  mask=before(early,Y)
  M=np.zeros(len(Y),np.int32);W=np.zeros(2,np.int32)
  n=lib.counts(len(X),X.ctypes.data,len(Y),Y.ctypes.data,M.ctypes.data,W.ctypes.data)
  assert n==len(early) and np.array_equal(mask.sum(1),M)
  assert np.array_equal(W,[np.sum(mask[i]&mask[i+1]) for i in (5,7)])
 print('explicit orders 12 passed')

interior=os.environ.get("INTERIOR")=="1"
times[:4]=np.linspace(1/6,2/3,4)
if interior:times[:]=[*np.linspace(.25,.75,4),.80]
R=32000
T=times[3]-times[0]
a=Polynomial([1,4]) if interior else hosts[1]
p,q=a(times[0]),a(times[3])
N=8192
# V = pi*delta^2/24 W(beta), beta^2=1-x/(T² sqrt(pi*s/24)).
# Integrate 24*(b²-y²)*(p+(q-p)(u+beta*y))⁴ over |y|<=b=min(u,1-u).
coeff=[]
for j in (0,2,4):
 def f(u):
  b=min(u,1-u)
  return 96*comb(4,j)*(p+(q-p)*u)**(4-j)*(q-p)**j*b**(j+3)/((j+1)*(j+3))
 coeff.append(quad(f,0,1,points=[.5])[0])
def W(x):return Polynomial(coeff)(1-x/(T*T*sqrt(pi*R/24)))
factor=4*p*q/sqrt(pi)
def trial(i):
 gen=np.random.default_rng([381104+int(interior),i])
 na,n,M,V=prepare(gen,a,R)
 # The transfer evaluates only the new long leg.
 try:H=estimate(M,V,n,R)[6]
 except ValueError:H=float('nan')
 x=gen.uniform(0,2,N)
 quiet=np.count_nonzero(gen.poisson(x*x*W(x))==0)
 raw=factor*quiet/N
 return [i,na,len(M)-9,n,quiet,H,raw,raw/H]
if __name__=='__main__':
 oracle()
 assert 2<T*T*sqrt(pi*R/24)
 rawref=p*q/sqrt(W(0))
 assert abs(rawref-sqrt(140/201))<1e-12
 finite=quad(lambda y:np.exp(-y*y*W(y)),0,2)[0]*factor/2
 print('raw limit %.8f finite %.8f oracle %.8f'%(rawref,finite,finite/rawref))
 with ProcessPoolExecutor(max_workers=min(os.cpu_count() or 1,4)) as ex: rows=list(ex.map(trial,range(32)))
 with open('interior.tsv' if interior else 'channel.tsv','w') as f:
  print('trial nA nB minima empty H raw corrected'.replace(' ','\t'),file=f)
  for row in rows:print(*row[:5],*['%.8g'%x for x in row[5:]],sep='\t',file=f)
 for j,name,truth in [(5,'H',rawref),(6,'raw',rawref),(7,'corrected',1.)]:
  y=np.array(rows)[:,j]
  print(name,'mean %.8f se %.8f within .03 %d/32'%(np.nanmean(y),np.nanstd(y,ddof=1)/sqrt(np.isfinite(y).sum()),(abs(y-truth)<.03).sum()))
 print('absent',np.isnan(y).sum(),'zero-filled %.8f'%(np.nansum(y)/len(y)))
