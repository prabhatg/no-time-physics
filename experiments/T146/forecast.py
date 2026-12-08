"""Resolve the final Gauss sector first, then contract all indistinguishable histories."""
from itertools import product
import numpy as np
from device import *
def solve(id,graph,th,k,chi,var):
 arms=GRAPHS[graph];d=len(arms);out=Record(id);C=coin(d,th);v0=initial(id)/np.sqrt(d*5**(d-1))
 for prefix in product(range(5),repeat=d-1):
  f=(*prefix,(-1-sum(prefix))%5)
  energy=electrical(arms,f)
  for port in range(d):
   collected={}
   for j,arm in enumerate(arms):
    source=list(f);source[j]=(f[j]+1)%5;start=electrical(arms,source)
    v=v0
    for h,scale in enumerate(arm):
     gate,sinks=hop(id,j,h,scale,source[j],th,k,chi,var)
     if port==0:
      for t,M in enumerate(sinks):out.loss[t]+=np.linalg.norm(M@v)**2
     v=gate@v
    tag=start if var=='electric_meter' else -1
    for mark,a in marks(id,var,j):
     key=tag,mark
     collected[key]=collected.get(key,0.)+a*C[port,j]*contact(id,j,d,th,var)@v
   for (start,mark),y in collected.items():
    end=energy;home=port==0
    if home:
     U,sinks=hop(id,-1,0,TRUNK,0,th,k,chi,var)
     for t,M in enumerate(sinks):out.loss[t]+=np.linalg.norm(M@y)**2
     y=U@y;end+=TRUNK
    w=end-start if start>=0 else 0
    out.exit(int(not home),y,w,end,start,mark,(*f,4 if home else 0))
 return out
