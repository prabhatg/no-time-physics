from chain import *
from functools import lru_cache
from fractions import Fraction as F
import numpy as np
N=32
def count(v,g,t):
 # number of eigenvalues strictly below t by inertia of adjacent minors
 a,b=t.numerator,t.denominator
 p,q=1,v[0]*b-a
 sign=1; flips=0
 for j in range(len(v)):
  if q:
   new=1 if q>0 else -1
   if sign!=new:flips+=1
   sign=new
  if j<len(g):p,q=q,(v[j+1]*b-a)*q-g[j]*b*b*p
 assert q!=0
 return flips
def find(v,g,i):
 l,h=F(-10000),F(10000)
 assert count(v,g,l)==0 and count(v,g,h)==len(v)
 for _ in range(315):
  m=(l+h)/2
  if count(v,g,m)<=i:l=m
  else:h=m
 return l,h
def solve(D,w,mix=True):
 allparts=list(chains(N,D,w,mix))
 assert sum(n*len(v) for _,n,v,g in allparts)==2**64
 center='central' if mix else 'middle'
 val={name:(v,g) for name,n,v,g in allparts}
 ground=find(*val[center],0)
 small='pair1' if mix else "right1"
 excited=find(*val[small],0)
 if count(*val[center],excited[0])>=2:excited=find(*val[center],1)
 def total(t):return sum(n*count(v,g,t) for name,n,v,g in allparts)
 assert total(ground[0])==0 and total(ground[1])==1 and total(excited[0])==1
 deg=total(excited[1])-1
 l,h=excited[0]-ground[1],excited[1]-ground[0]
 assert deg>0 and 0<l and h-l<F(1,10**85)
 print('Delta,w,mix, ground, gap, mult, gate',D,w,int(mix),'%.11g'%ground[0],'%.11g'%l,deg,l>F(1,100))
 assert h<F(1,100) or l>F(1,100)
 if D==16 and mix:
  i=w//2
  threshold=[0,19840635,39919597,59946308][i]
  assert F(threshold,10**7)<l and h<F(threshold+1,10**7) and deg==64
  gc,vec=np.linalg.eigh(matrix(*val[center]))
  ec,act=np.linalg.eigh(matrix(*val['pair1']))
  assert abs(float(l)-(ec[0]-gc[0]))<1e-11
  # c^dagger_0 and d^dagger_0 acting on the ground. 0 is the first spin label.
  v=vec[:,0]; u=act[:,0]
  c=np.array([0,v[-1]]+[v[m+1]*np.sqrt(m/N) for m in reversed(range(1,N+1))])
  d=np.array([v[-1],0]+[-v[m+1]*np.sqrt(1-m/N) for m in reversed(range(N))])
  assert abs(c@c-.5)<1e-10 and abs(d@d-.5)<1e-10
  assert np.max(abs((ec-gc[0])*(c@act)-w*(d@act)))<1e-10
  print('numeric single-label addition c,d',round((c@u)**2,9),round((d@u)**2,9))
for D in [16,64,256,1024]:
 for w in [2,4,6]:
  solve(D,w)
for w in [2,4,6]:solve(16,w,False)
