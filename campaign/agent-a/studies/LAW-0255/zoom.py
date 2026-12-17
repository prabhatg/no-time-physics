import run as r
import numpy as np,ctypes as ct,sys
from scipy.signal import resample
from scipy.ndimage import map_coordinates
from concurrent.futures import ThreadPoolExecutor
P=r.P
fn=ct.CDLL(sys.argv[2]).follow
fn.argtypes=[P,ct.c_int]+[ct.c_double]*5+[ct.c_int]*2+[P]
L=2*np.pi/.005
def launch(j):
 seed,N,km,amp=j
 if amp==0:
  # control on an isolated upward pulse
  return np.stack([np.full((N,)*3,a) for a in [.25,r.p(.25)]])
 Y=.1;dy,dp,pred,delay=r.seeds(N,.005,km,seed,amp,4,Y)
 init=32*r.quad(lambda y:(3*r.H+r.gamma*y**6)*r.p(y),0,Y)[0]
 z=np.r_[Y+dy,np.sqrt(r.p(Y)**2-init/16)+dp,0.,0.]
 log=np.zeros((4096,19));buf=np.r_[pred,np.zeros(N**3)]
 t0=-r.quad(lambda y:1/r.p(y),Y,r.top)[0]
 assert r.march(N,.005,4,.08,280,t0,1.,z,r.DOP853.A.copy(),r.DOP853.B,log,buf)>0
 return z[:-2].reshape(2,N,N,N)
def zoom(job):
 i,(key,n,order,dt,extra)=job
 seed,N,km,amp=key
 z=cache[key].copy()
 for a in [1,2,3]:z=resample(z,n,axis=a)
 z=np.ascontiguousarray(z)
 h=L/n;t=280.;pos=np.zeros(3);cuts=[];log=np.zeros((5000,17))
 # first global grid uses mirror boundary, replace with periodic if needed
 if amp:
  shift=(np.array(z[0].shape)//2-np.unravel_index(z[0].argmax(),z[0].shape))
  pos-=shift*h
  z=np.roll(z,shift,(1,2,3))
  for level,target in enumerate([.032,.06,.115,.23,.43]+([.60] if extra else [])):
   if level==4:
    cnt=fn(z,n,h,t,600.,.25,.08,order,-1,log)
    assert cnt>0
    t=log[cnt-1,0]
    a=np.unravel_index(z[0].argmax(),z[0].shape)
    ax,ay,az=a
    # Record near-.25 launch curvature and center before selecting later sample
    y=z[0];p=z[1][a];b=y[a];lap=0
    for j in range(3):
     u=np.eye(3,dtype=int)[j]
     lap+=((4/3 if order==4 else 1)*(y[tuple(a+u)]+y[tuple(a-u)]-2*b)-
           (1/12 if order==4 else 0)*(y[tuple(a+2*u)]+y[tuple(a-2*u)]-2*b))/h**2
    anchor=pos+(np.array(a)-n//2)*h
    initial=[t,b,p,lap,16*p*p+(1-b**4)**2,*anchor]
   count=fn(z,n,h,t,600.,target,min(dt*12,h*.16,.20/target),order,-1,log)
   assert count>0
   t=log[count-1,0]
   mid=n//2
   a=np.unravel_index(z[0].argmax(),z[0].shape)
   if t>=600 or np.max(abs(np.array(a)-mid))>=mid*.75:return [i,key,n,order,dt,extra,cuts,pos,a,t,-1,None,None]
   pos+=h*(np.array(a)-mid)
   cuts.append([i,level,t,h,z[0][a],*a,*pos])
   if level==3: anchor=pos.copy()
   coords=np.indices((n,)*3)*.5-mid*.5+np.array(a)[:,None,None,None]
   z=np.array([map_coordinates(q,coords,order=5,mode='reflect') for q in z])
   h*=.5
 else:h=L/n/32;anchor=pos.copy();initial=[t,.25,r.p(.25),0.,1.,*pos]
 R=round(4/h)
 count=fn(z,n,h,t,t+min(25.,h*(n/2-3)-4),5.,dt,order,R,log)
 assert count>0
 a=log[:count].copy()
 return (i,key,n,order,dt,extra,cuts,pos,anchor,h,R,a,initial)
