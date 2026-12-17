from math import comb,pi,sqrt,log,exp,asinh
import numpy as np
from fractions import Fraction as Fr
rng=np.random.default_rng(213903)
n=8192
pop=rng.poisson(24*n)
events=rng.uniform([-1,0,-1,-1],[1,3,1,1],size=(pop,4))
print('Poisson sample',pop)
def cone(a,b):
 d=b-a
 return (d[...,0]>0)&(d[...,0]**2>(d[...,1:]**2).sum(axis=-1))
def boost(v):
 t,x,y,z=np.moveaxis(v,-1,0)
 return np.stack(((5*t+3*x)/4,(3*t+5*x)/4,y,z),-1)
def scan(fn):
 E=fn(events)
 masks=[]
 for p,x,y in [(5/12,13/12,0),(5/6,13/6,0),(65/72,97/72,0),(5/12,13/12,2/3)]:
  a=fn(np.asarray([-p,x,0,0]))
  b=fn(np.asarray([p,x,y,0]))
  masks.append(cone(a,E)&cone(E,b))
 Q=E[masks[0]]
 order=cone(Q[:,None,:],Q[None,:,:])
 return np.array(masks),order
masks,order=scan(lambda x:x)
assert all(np.array_equal(x,y) for x,y in zip((masks,order),scan(boost)))
N,F,D,X=map(int,masks.sum(axis=1))
print('near far double transverse, strict near relations',N,F,D,X,order.sum())
print('boost incidence and near order preserved')
print('expected counts',*[round(pi*n/24*x**4,4) for x in [5/6,5/3,65/36,.5]])
# All estimates in chord or count units, no density, time, coordinates, rapidity or temperature.
def read(N,F,D,X):
 if min(N,F,D,X)<=0 or X>=N or D<=16*N:return None
 far=(F/N)**.25
 near_s_over_r=sqrt(sqrt(D/N)-4)
 d=near_s_over_r*sqrt(1-sqrt(X/N))
 r=N**.25/near_s_over_r
 return far,d,r,asinh(near_s_over_r/2)
q=read(N,F,D,X)
print('far/near lapse, d/r, r in count units, half boost')
print('invalid' if q is None else ' '.join(f'{x:.7f}' for x in q))
if q:
 print('clock and arm 10 percent gates',abs(q[0]/2-1)<=.1,abs(q[1]*1.5-1)<=.1)
 print('radius relative error',round(q[2]/(pi*n/24)**.25-1,7))
 print('conditional far/near T',round(1/q[0],7))
 print('equal rates control failure',abs(1/2-1)>.1)
# Four-layer operator conditioned on top. Field equals one inside diamond and on top, zero elsewhere.
histo=np.bincount(order.sum(axis=1))
print('counts by number of successors')
print(*histo)
for e in [Fr(1),Fr(1,4)]:
 H=-1+e*sum(int(c)*sum(d*comb(m,j)*e**j*(1-e)**(m-j) for j,d in enumerate([1,-9,16,-8]) if j<=m) for m,c in enumerate(histo))
 print('retention, normalized response L2 B/h, B',e,round(float(H),7),round(float(4/sqrt(6)*sqrt(n*e)*H),7))
