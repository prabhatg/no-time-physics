# Conditional effective fluids beyond the resolved microscopic impulse
import run as a
import numpy as np
from math import pi,sqrt,exp
from concurrent.futures import ThreadPoolExecutor
import sys
def stress(i):
 n=12;l=n**3;Y=.05
 dy,dp,pred,delay=a.seeds(n,.005,.02,254+i,1,4,Y)
 init=32*a.quad(lambda y:(3*a.H+.3*y**6)*a.p(y),0,Y)[0]
 z=np.r_[Y+dy,sqrt(a.p(Y)**2-init/16)+dp,0.,0.]
 log=np.zeros((4096,19));buf=np.r_[pred,np.zeros(l)]
 t0=-a.quad(lambda y:1/a.p(y),Y,a.top)[0]
 count=a.march(n,.005,4,.10,150.,t0,.30/a.gamma,z,a.DOP853.A.copy(),a.DOP853.B,log,buf)
 assert count>0
 b=log[:count]
 t,y,s,w,K,D,U,y4,Q,L,e,r,over,neg,lo,hi,cr,n2,hit=b.T
 bal=e+D+Q+L
 return [i,max(abs(bal-bal[0])),max(s),min(y[t>0]),max(hi),t[Q>=.99][0],Q[-1]],b
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool,open('rapid.csv','w') as f:
  print('id,t,y,sigma,p,K,D,U,y4,Q,L,e,rms,over,neg,lo,hi,corr,n2,event',file=f)
  for row,t in pool.map(stress,range(3)):
   print('fast',*['%.10g'%x for x in row])
   for r in t:print(row[0],*['%.12g'%x for x in r],sep=',',file=f)
