"""Numerical independent pole proposals using the unsubtracted current sums."""
import numpy as np
from scipy.optimize import brentq
import sys
def solve(W,L,face):
 a=2*np.pi/W
 p=2*np.pi*np.arange(L)/L
 if face:
  k=3*(2+np.cosh(a))/(2+np.cos(p))-2
  e=np.arccosh(k)
  f=(e/a)**2-1
  d=2*e/a*(k+2)*np.sin(p)/((2+np.cos(p))*np.sinh(e))
  if face==2:
   f+=3.019*np.sin(p/2)**8/a**2
   d+=4*3.019*np.sin(p/2)**7*np.cos(p/2)/a
 else:
  f=4*np.sin(p/2)**2/a**2
  d=2*np.sin(p)/a
 u,v=np.triu_indices(L//2+1)
 def n(i):return 1+((i>0)&(2*i<L))
 mult=n(u)*n(v)*(1+(u!=v))/(a*L)**3
 base=1+f[u]+f[v];dj=(d[u]**2+d[v]**2)/2
 for P in [.25,1,2,W/2]:
  if L==16*W and P!=2:continue
  q=round(P*L/W)
  D=(2*np.sin(a*P/2)/a)**2
  i=np.arange(L)
  other=(-i-q)%L
  idx=i[i<=other];weight=(1+(idx!=other[idx]))[:,None]*mult
  x=np.sqrt(base+f[idx,None]);y=np.sqrt(base+f[(idx+q)%L,None])
  s=x+y
  c=(dj*weight*(x**-3+y**-3)).sum()/8
  R=dj*weight/(2*x*y*s)
  M=c-R.sum()
  threshold=np.min(s)**2
  Z=(((x-y)**2/(2*x*y*s))*weight).sum()/D
  S=s**2
  def diff(z):return M-z*np.sum(R/(S-z))
  # At the first charged-pair threshold, the collinear transverse matrix element vanishes.
  if diff(threshold*(1-1e-10))<0:
   z=brentq(diff,0,threshold*(1-1e-10),xtol=1e-13)
   residue=Z/np.sum(R*S/(S-z)**2)
  else:z=residue=0
  poles=[]
  if face and P<=2 and q*2!=L:
   for m in (1.5,1.99):
    B0=np.sum(weight/(x*(4*x*x-m*m))+weight/(y*(4*y*y-m*m)))/2
    F=weight*s/(2*x*y)
    def residual(value):return np.sum(F/(S-value))-B0
    z0=brentq(residual,0,threshold*(1-1.e-11))
    poles.append(round(z0*1e8))
    print('bubble',W,L,face,P,m,'c',np.sqrt(z0-m*m)/P,'S',(np.sqrt(threshold)-np.sqrt(z0))/(np.hypot(P,2)-np.hypot(P,m)),file=sys.stderr)
  print(W,L,face,q,round(z*1e8),*[round(x*1e8) for x in [Z,M,threshold,c]],*(poles or [0,0]),flush=True)
  print(W,L,face,P,'c',round(np.sqrt(z)/P,5),'static',round(D*Z/M,6),'res',round(residue,6),'Z',round(Z,6),file=sys.stderr)
for face in [1,0,2]:
 for W in (8,12,16,24,32,48,64):
  solve(W,4*W,face)
  if W<=16 and face!=2:solve(W,8*W,face)
solve(16,128,2)
solve(16,256,2)
solve(32,512,2)
