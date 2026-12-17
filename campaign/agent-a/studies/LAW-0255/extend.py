from zoom import *
from scipy.special import spherical_jn
from scipy.integrate import solve_ivp
from pathlib import Path
src=Path('zoom.py').read_text().split('def zoom(job):')[1]
src=src.replace('   pos+=','''   if level==4:a=tuple(mid+np.rint((anchor-pos)/h).astype(int))
   pos+=''').replace('   coords=', '''   if level==3 and wider:
    n+=16
    mid=n//2
   coords=''')
# Reuse the exact integrator, with these two mesh changes.
exec('def fixed(job):'+src)
def locate(key):
 seed,N,km,amp=key
 impulse=r.seeds(N,.005,km,seed,amp,4,.1)[2].reshape((N,)*3)
 wave=np.meshgrid(*([np.fft.fftfreq(N)*N]*3),indexing='ij')
 t=280+np.sqrt(8)/.1-r.quad(lambda y:1/r.p(y),.1,r.top)[0]
 u=.005*t*np.sqrt(sum(x*x for x in wave));u[0,0,0]=1
 q=-np.fft.fftn(impulse)*15*spherical_jn(2,u)/u**2*t**4/1280
 q[0,0,0]=0
 a=np.fft.ifftn(q).real
 for j in range(3):a=resample(a,96,axis=j)
 return L*np.array(np.unravel_index(a.argmax(),a.shape))/96-L/2,a.max()
def solve(out):
 i,key,n,order,dt,extra,cuts,pos,anchor,h,R,a,init=out
 if a is None:
  print('unresolved',i,key)
  return
 t0,b,p,l,E0,*pt=init
 K=-l/p
 def motion(t,q):
  y,v=q
  return [v,y**3*(1-y**4)/4-K*v]
 pred=solve_ivp(motion,(t0,t0+33),[b,p],method='DOP853',events=lambda t,q:q[0]-1,atol=1e-12,rtol=1e-12)
 T=pred.t_events[0];loss=E0-16*pred.y_events[0][1,1]**2
 t,y,v,lap,g2,e,peak,X,Y,Z,k,u,d,Et,W,sh,Q=a.T
 hit=np.where((y[:-1]-1)*(y[1:]-1)<0)[0]
 ts=[t[j]+(t[j+1]-t[j])*(1-y[j])/(y[j+1]-y[j]) for j in hit]
 if len(ts)<2:
  print('miss',i,key,t[-1],max(y))
  return
 location,q=locate(key)
 sep=lambda a:np.linalg.norm((location-a+L/2)%L-L/2)
 assert np.linalg.norm(pos-anchor)<1e-8
 press=k-u-d/3
 vals=[key[0],n,sep(cuts[0][-3:]),sep(anchor),q,K,E0,T[0],ts[0],T[1],ts[1],loss,E0-np.interp(ts[1],t,e),T[2] if len(T)>2 else -1,ts[2] if len(ts)>2 else -1,len(ts),t[-1],e[-1],W.min(),np.trapezoid(press,t)/np.trapezoid(Et,t),max(abs(Et-Et[0]-W)),max(sh)]
 print(*['%.11g'%z for z in vals],flush=True)
if __name__=="__main__":
 print('seed n d032 d25 linearMax K E0 riseODE rise fallODE fall lossODE loss rise2ODE rise2 hits end eEnd minWork localW err shear')
 with ThreadPoolExecutor(3) as pool:
  keys=[(s,24,.02,1.) for s in range(254,262)]
  cache=dict(zip(keys,pool.map(launch,keys)))
  for wider in [False,True]:
   for out in pool.map(fixed,enumerate((k,48,4,.1,0) for k in (keys[:2] if wider else keys))):solve(out)
