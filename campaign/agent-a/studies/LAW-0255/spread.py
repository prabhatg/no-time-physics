import extend as ex
from zoom import *
from scipy.integrate import solve_ivp
def eigen(z,at,h,i):
 y=z[0]; p=z[1][at]; v=np.eye(3,dtype=int)
 def f(a):return y[tuple(a)]
 A=np.zeros((3,3))
 for j,u in enumerate(v):
  A[j,j]=(16*(f(at+u)+f(at-u))-30*f(at)-f(at+2*u)-f(at-2*u))/12
  for k,w in enumerate(v[:j]):
   A[j,k]=A[k,j]=sum(a*b*f(at+a*u+b*w) for a in [-1,1] for b in [-1,1])/4
 curv[i]=np.linalg.eigvalsh(-A/(p*h*h))
curv={}
exec('def shape(job):'+ex.src.replace('    initial=', '    eigen(z,a,h,i)\n    initial='))
def calc(out):
 i,key,n,order,dt,extra,cuts,pos,anchor,h,R,a,init=out
 if a is None:
  print('unresolved',key,n)
  return
 t0,b,p,l,E0,*pt=init
 K=-l/p
 k=curv[i]
 assert abs(K-sum(k))<1e-10
 assert min(k)>-1/33
 t,y=a.T[:2];e=a.T[5]
 hit=np.where((y[:-1]-1)*(y[1:]-1)<0)[0]
 ts=[t[j]+(t[j+1]-t[j])*(1-y[j])/(y[j+1]-y[j]) for j in hit]
 if len(ts)<2:
  print('miss',key,n)
  return
 vals=[key[0],n,h,*k,ts[0],ts[1],E0-np.interp(ts[1],t,e),ts[2] if len(ts)>2 else -1]
 for rate in [lambda s:K,lambda s:K/(1+s*K/3),lambda s:sum(k/(1+s*k))]:
  def motion(s,q):
   y,v=q
   return [v,y**3*(1-y**4)/4-rate(s)*v]
  sol=solve_ivp(motion,(0,33),[b,p],method='DOP853',events=lambda t,q:q[0]-1,atol=1e-12,rtol=1e-12)
  T=sol.t_events[0]+t0
  loss=E0-16*sol.y_events[0][1,1]**2
  vals.extend([T[0],T[1],loss,loss/vals[8]-1,T[2] if len(T)>2 else -1])
 print(*['%.11g'%z for z in vals],flush=True)
print('seed n h k1 k2 k3 rise fall loss rise2',' '.join(x+'_'+y for x in ['const','iso','free'] for y in ['rise','fall','loss','err','rise2']))
with ThreadPoolExecutor(3) as pool:
 keys=[(s,24,.02,1.) for s in range(262,268)]
 cache=dict(zip(keys,pool.map(launch,keys)))
 for wider in [False,True]:
  js=[(k,48,4,.1,0) for k in keys]+[(keys[0],64,4,.1,0)]
  for out in pool.map(shape,enumerate(js[1:2] if wider else js)):calc(out)
