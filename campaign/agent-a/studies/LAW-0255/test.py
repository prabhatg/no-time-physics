from zoom import *
import zoom
def jobs():
 for seed in [254,255,256,257]:
  for n in [48,64]:yield (seed,24,.02,1.),n,4,.10,0
 for n,order,dt,extra in [(48,4,.05,0),(48,2,.10,0),(72,4,.10,0),(72,4,.08,1)]:yield (254,24,.02,1.),n,order,dt,extra
 yield (254,24,.02,0),48,4,.08,0
 for k in [(254,32,.02,1.),(254,24,.03,1.),(254,24,.02,2.),(254,24,.02,.5)]:yield k,48,4,.10,0
def emit(f,*values):
 print(*['%.11g'%x for x in values],file=f,flush=True)
def score(res):
 i,key,n,order,dt,extra,cuts,pos,anchor,h,R,a,init=res
 for c in cuts:emit(crop,*c)
 if a is None:
  print('unresolved',i,key,anchor,h,flush=True)
  return
 t,y,v,lap,g2,e,peak,X,Y,Z,k,u,d,E,W,sh,Q=a.T
 for row in a:emit(path,i,*row)
 t0,Y0,p0,l0,E0,*center=init
 curv=-l0/p0
 J=r.I-r.quad(r.p,0,Y0)[0]-r.quad(r.p,0,1)[0]
 forecast=32*curv*J
 rise=np.where((y[:-1]<1)&(y[1:]>=1))[0]
 fall=np.where((y[:-1]>1)&(y[1:]<=1))[0]
 if len(fall)==0 or len(rise)==0:
  print('miss',i,key,t[-1],max(y),min(y),flush=True)
  return
 def cross(b):
  j=b[0];a=(1-y[j])/(y[j+1]-y[j])
  return t[j]+a*(t[j+1]-t[j])
 tr=cross(rise);tf=cross(fall)
 # Interpolate energy rather than energy of the interpolated state
 loss=E0-np.interp(tf,t,e)
 predTime=t0+r.quad(lambda x:1/r.p(x),Y0,1)[0]
 emit(sys.stdout,i,*key,n,order,dt,extra,h,t0,Y0,curv,forecast,predTime,tr,tf,loss,1-np.interp(tf,t,e),max(y),np.linalg.norm(anchor-pos),max(abs(E-E[0]-W)),min(W),max(sh),np.trapezoid(Q,t),min(e),t[-1],*pos,*anchor)
if __name__=='__main__':
 js=list(jobs())
 print('id seed base band amp n order dt extra h t0 Y K pred timeEst rise fall loss deficit maxY shift err flux shear heat minE end x y z X Y0 Z')
 with ThreadPoolExecutor(3) as pool,open('stages.log','w') as crop,open('paths.log','w') as path:
  keys=list(dict.fromkeys(x[0] for x in js))
  zoom.cache=dict(zip(keys,pool.map(launch,keys)))
  for result in pool.map(zoom.zoom,enumerate(js)):score(result)
