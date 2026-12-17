"""Translation orbit certificate, both seams, all spins or all staggered occupations."""
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh,cholesky
from functools import lru_cache
from math import sqrt
from itertools import product
import sys
ctx.prec=140
C=10**8
odd=170
rot=lambda x,h: ((x<<h)|(x>>(8-h)))&255
def bits(n):return [x for x in range(256) if x.bit_count()==n]
def configs(q,model):
 if model=='spin':return bits(q)
 if model=='sea':return bits(q+4)
 return [x for x in bits(q+4) if x&odd==odd]
@lru_cache(None)
def coeff(d,r,s,l):
 # d/10^8 times sqrt(r/s) exp(-i l pi/8)
 t=arb.pi()*l/8
 z=(arb(d)/C)*(arb(r)/s).sqrt()
 x=z*t.cos();y=-z*t.sin()
 a=float(x);b=float(y)
 assert abs(x-arb(a))+abs(y-arb(b))<arb('1e-13')
 return complex(a,b)
def orbit(model,a,b):
 spin=model=='spin'
 n=8 if spin else 4
 loc={}
 reps=[]
 for state in product(configs(a,model),configs(b,model),range(256 if spin else 1)):
  if state in loc:continue
  order=[];r=state
  while r not in loc:
   loc[r]=(len(reps),len(order));order.append(r)
   r=tuple(rot(x,8//n) for x in r)
  assert r==state
  reps.append((state,len(order)))
 return n,reps,loc
def row(model,X,d,t,u):
 x,y,z=X
 if model=='spin':
  m=x.bit_count()+y.bit_count()
  diag=m*(d-C)+2*C*((x&z).bit_count()+(y&z).bit_count())+(C//8)*(2*(z^rot(z,1)).bit_count()-8)
  for i in range(8):yield (x,y,z^(1<<i)),-C,0
  hops=[(1,-t)]
 else:
  diag=d*((x^odd).bit_count()+(y^odd).bit_count())-u*((x^odd)&(y^odd)).bit_count()
  hops=[(2,-t)]
  if model=='sea':hops+=[(1,-5*C//8)]
 yield X,diag,0
 for h,v in hops:
  for s,w in enumerate((x,y)):
   for i in range(8):
    if (w>>i)&1:
     for j in [h,-h]:
      k=(i+j)%8
      if not (w>>k)&1:
       r=list(X);r[s]^=(1<<i)|(1<<k)
       yield tuple(r),v,j

def matrix(model,tab,k,seam,x):
 n,reps,loc=tab
 cols={i:j for j,i in enumerate(i for i,(_,r) in enumerate(reps) if k*r%n==0)}
 H=np.zeros((len(cols),len(cols)),dtype=complex)
 for i,ii in cols.items():
  state,r=reps[i]
  terms=0
  for v,d,h in row(model,state,*x):
   terms+=1
   j,z=loc[v]
   if j in cols:H[ii,cols[j]]+=coeff(d,r,reps[j][1],(z*k*(16//n)+h*seam)%16)
  assert terms<=36
 assert np.max(abs(H-H.conj().T))<1e-10
 assert np.max(np.sum(abs(H),axis=1))<100
 return H

def bound(H):
 n=len(H)
 assert 0<n<=2100
 if np.max(abs(H.imag))<1e-14:H=H.real.copy()
 B=(H+H.conj().T)/2
 # exact unrounded block differs by < 1e-10 in max row norm
 if n==1:return round(float(B[0,0])*C)
 e,y=eigh(B,subset_by_index=[0,0],check_finite=False)
 v=y[:,0];m=round(float(e[0])*C)
 Q=B.copy()
 Q[np.diag_indices(n)]-=m/C
 assert abs(v.conj()@v-1)<1e-10 and (v.conj()@(Q@v)).real<1e-8
 Q[np.diag_indices(n)]+=1e-7
 L=cholesky(Q,lower=True,check_finite=False)
 residual=np.max(np.sum(abs(Q-L@L.conj().T),axis=1))
 R=abs(L)
 slack=1e-11*np.max(R@R.sum(axis=0))
 assert residual+slack<9e-8,(n,residual,slack)
 return m
def primary():
 for model in ('spin','bare','sea'):
  x={'spin':(0,62500000,0),'bare':(141421356,20710678,37527293),'sea':(111570472,3979997,41633638)}[model]
  states=[(0,0),(1,0),(1,1)]
  for a,b in states:
   tab=orbit(model,a,b);n=tab[0]
   for seam in [0,1]:
    if model=='spin' and a+b==0 and seam:continue
    ks=range(n) if (not a+b or a+b==1) else [0,2] if not seam else [1]
    if model=='bare' and a+b==0:ks=[0]
    for k in ks:
     if a+b<2 and (-k-(a+b)*seam)%n<k:continue
     H=matrix(model,tab,k,seam,x)
     m=bound(H)
     print(model,a+b,seam,k,len(H),m,flush=True)
if __name__=='__main__':primary()
