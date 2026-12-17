import numpy as np
import paths as p
from score import run
def barrier(j,r):
 z=p.grid(r);x=p.fixed(z);var=np.diff(1/x)*(p.amps[j]/3)**2
 M=p.matter(z)
 rng=np.random.default_rng(990167+1000*j+r)
 low=high=seen=0
 for _ in range(8):
  a=p.N//8
  d=np.full(a,p.D0)
  l=np.ones(a);h=np.ones(a)
  survive=np.ones(a,dtype=bool)
  for i,t in enumerate(var):
   e=d+np.sqrt(t)*rng.standard_normal(a)
   def inside(m):
    return -np.expm1(-2*np.maximum(d+m,0)*np.maximum(e+m,0)/t)
   l*=inside(M[i]);h*=inside(M[i+1])
   d=e
   survive&=d+M[i+1]>0
  assert np.all(l<=h) and np.all(h<=survive)
  low+=l.sum();high+=h.sum();seen+=survive.sum()
 print('conditional survival',j,r,seen,'mean lower upper %.6f %.6f'%(low/p.N,high/p.N))
if __name__=='__main__':
 for i in (0,2):
  for j in (0,1):run(j,i,2)
  for r in (8,32,128):barrier(i,r)
