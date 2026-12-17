from flow import *
from scipy.integrate import DOP853
import ctypes as ct,sys
from concurrent.futures import ThreadPoolExecutor
lib=ct.CDLL(sys.argv[1])
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
lib.evolve.argtypes=[ct.c_double,ct.c_double,P,P,P,P,ct.c_int,P]
lib.evolve.restype=None
A=np.ascontiguousarray(DOP853.A)
B=np.ascontiguousarray(DOP853.B)
C=3*(M*5e-12)**2
def solve(case):
 u,dt=case
 z=np.array([log(1.e-16),u*1.e-16*(sqrt(21)-3)/2,0,4*u*u,0,0,0,0])
 lib.evolve(u,dt,A,B,grid,poly,len(grid),z)
 Q,l,b,y,v,p,w,N=z
 F=float(trace(b*C))/C
 T=float(temp(b*C))
 scale=3*T/(4*target*(4*b-F))
 U=u*u*expm1(2*Q)**2
 K=2*l*l/3
 h=hub(b+U+K,y+p,v+w)
 assert (U+K)/b<1e-18 and np.isfinite(z).all()
 p-=F
 def norm(y,v):return (y*y+v*v+3*h*y*v)*scale
 r,t=norm(y,v),norm(p,w)
 pair=(2*(y*p+v*w)+3*h*(y*w+v*p))*scale
 correction=-(.5*(y+p)+.75*F)*(y+p)**2*scale
 total=norm(y+p,v+w)+correction
 assert abs(total-r-t-pair-correction)<1.e-8
 return [u,dt,total,r,t,pair,correction,y,v,p,w,F,h,b,T,scale]
print('curve u step C rolling thermal cross correction yr vr yt vt F h b T scale')
for name,sign,width in [('base',0,.12),('plus',1,.12),('minus',-1,.12),('wide',0,.24)]:
 trace,temp,energy,_=bath(sign,width)
 grid=np.ascontiguousarray(trace.x/C)
 poly=np.ascontiguousarray(trace.c.T*[C*C,C,1,1/C])
 g=[i/10000 for i in range(500,661)]+[.0623193]
 with ThreadPoolExecutor(2) as pool:
  initial=list(pool.map(solve,[(u,.2) for u in g]))
  refine=set([0,10,20,40,60,80,100,110,120,130,140,150,160,161])
  for i in range(160):
   if (initial[i][2]-1)*(initial[i+1][2]-1)<=0:refine.update([i,i+1])
  refined=list(pool.map(solve,[(g[i],.1) for i in sorted(refine)]))
 for row in initial+refined:
  print(name,*['%.12g'%x for x in row])
 sys.stdout.flush()
