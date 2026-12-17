from flow import *
from concurrent.futures import ThreadPoolExecutor
from scipy.integrate import DOP853
import ctypes as ct,sys
lib=ct.CDLL(sys.argv[1])
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
lib.evolve.argtypes=[ct.c_double,ct.c_double,P,P,P,P,ct.c_int,P,ct.c_double]
lib.evolve.restype=None
A=np.ascontiguousarray(DOP853.A)
B=np.ascontiguousarray(DOP853.B)
trace,temp,energy,_=bath()
def solve(job):
 i,dt=job
 u=i/2e4
 z=np.array([log(1.e-16),u*1.e-16*(sqrt(21)-3)/2,0,4*u*u,0,0,0,0,0,0,0,0,0,0,0])
 lib.evolve(u,dt,A,B,grid,poly,len(grid),z,float(energy(170))/C)
 Q,l,b,y,v,p,w,N,X,V,tc,peak,Yc,Vc,hc=z
 F=float(trace(b*C))/C
 T=float(temp(b*C))
 scale=3*T/(4*target*(4*b-F))
 U=u*u*expm1(2*Q)**2
 K=2*l*l/3
 h=hub(b+U+K,y+p,v+w)
 assert (U+K)/b<1e-7 and np.isfinite(z).all()
 Y=y+p-F; Z=v+w
 def amp(a,b,h):return complex(sqrt(1-2.25*h*h)*a,b+1.5*h*a)
 full=amp(Y,Z,h)*sqrt(scale);early=amp(X,V,h)*sqrt(scale);late=full-early
 corr=-(.5*Y+.75*F)*Y*Y*scale
 ang=np.angle
 return [m,u,dt,float(temp(peak*C)),abs(full)**2+corr,abs(early)**2,abs(late)**2,ang(early*late.conjugate()),corr,tc,ang(amp(Yc,Vc,hc)),ang(early),ang(late),ang(np.exp(1j*(ang(early)-ang(amp(Yc,Vc,hc))+3400-tc))) if tc else 0,Y,Z,h,scale,(U+K)/b]
print('meV u step Tmax total prior post phase correction tc startArg endArg postArg wkbError Y V h scale rollratio')
for m in [4,5,6,2,3,7,8,10,15,20]:
 C=3*(M*m*1e-12)**2
 grid=np.ascontiguousarray(trace.x/C)
 poly=np.ascontiguousarray(trace.c.T*[C*C,C,1,1/C])
 ix=list(range(880,1281,1 if m in [4,5,6] else 4))
 with ThreadPoolExecutor(4) as pool:
  rows=list(pool.map(solve,[(i,.2) for i in ix]))
  sel=set(ix[::40]+[ix[-1]])
  for i,(a,b) in enumerate(zip(rows,rows[1:])):
   if (a[4]-1)*(b[4]-1)<0:sel.update(ix[i:i+2])
  rows+=list(pool.map(solve,[(i,.1) for i in sorted(sel)]))
 for row in rows:print(*['%.12g'%x for x in row])
 sys.stdout.flush()
