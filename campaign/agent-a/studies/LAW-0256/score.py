from forward import fresh
from extra import more,cubes
import plane as r,other,numpy as np
from scipy.optimize import brentq
from pathlib import Path
def emit(f,*a):print(*['%.10g'%x for x in a],file=f)
def tent(log,start):
 for i in range(200,len(log),40):
  a=log[i-200:i+1];w=1-np.abs(np.arange(-100,101))/100
  u,k,d,m,n,b,mu=(w@a/100)[:7];E=u+k+d
  q=u+.5*(d-k)
  acc=4*(a[0,3]-2*a[100,3]+a[200,3])/10000
  drag=w@a[:,13]/100 if a.shape[1]>13 else 0
  pred=1-n-4*acc-8*drag
  yield [start+i*.5,E,n,b,q,1-n,pred,(E-4*q)/(3*E),acc,drag]
def first(t,b):return t[np.where(b)[0][0]] if np.any(b) else -1
def uv(x):
 n=len(x)
 mask=np.zeros(x.shape,dtype=bool)
 for i in range(x.ndim):
  a=[1]*x.ndim;a[i]=n
  mask|=np.abs(np.fft.fftfreq(n).reshape(a))>=.25
 power=abs(np.fft.fftn(x))**2
 return power[mask].sum()/power.sum()
def walls(y,h):
 a=y.reshape(-1,len(y));N=0
 for row in a:
  v=row[np.abs(row)>=.8]
  if len(v):N+=(v*np.roll(v,1)<0).sum()
 D=np.abs(a-np.roll(a,1,axis=1)).max()
 return N,16*(.8-.8**5/5)*N/(a.size*h)/(1+np.max(y*y)*h*D/2)
def impulse(j,a,i):
 # Recover pre-200 trajectory to include, not erase, the first excursion.
 s=other if i==24 else r
 out=[]
 old=s.march
 def call(*args):
  n=old(*args);out.append(args[-2][:n].copy());return n
 s.march=call
 seed,n,k0,km,sub,amp,N=j
 s.launch(seed,k0,km,amp,N)
 s.march=old
 pre=out[0]
 t=np.r_[pre[:-1,0],np.arange(len(a))*.5+200]
 area=np.r_[4-4*pre[:-1,6]-2*pre[:-1,5]+2*pre[:-1,4],4-4*a[:,0]-2*a[:,2]+2*a[:,1]]
 for B in ([0] if i==24 else [0,165407,330814]):
  d=(11 if i==24 else 1500)**4/(2.435e18*5e-12)**2
  be=1/np.sqrt(6)
  A=lambda q:np.exp(be*q+B*q*q/2)
  alpha=lambda q:be+B*q
  eq=lambda q:(q if B else 3*be*A(q)**2*np.expm1(2*be*q))+4*d*alpha(q)*A(q)**4
  q=brentq(eq,-be/B if B else -1.,0.,xtol=1e-25)
  a0=A(q);al=alpha(q);e=5e-12/s.mi/a0
  upp=1 if B else a0**2*(2*a0**2-1)
  freq=np.sqrt(upp+(B+4*al**2)*a0**4*4*d)
  # Finite-time harmonic response around the initial equilibrium.
  kernel=np.exp(1j*freq*e*(t[-1]-t))
  Z=e*al*a0**4*d*np.trapezoid(area*kernel,t)
  emit(grav,i,B,q,freq,e*freq*(t[-1]-t[0]),np.trapezoid(area,t),Z.real,Z.imag/freq)
alljobs=list(r.jobs())+more()+cubes()+fresh()+[(256,384,.01,.04,4,1,48)]
with open('table.log','w') as f,open('tent.log','w') as g,open('closure.log','w') as out,open('impulse.log','w') as grav:
 print('id seed n k0 km sub amp N h E0 drift both firstTent five firstDirect lastW lastQ N yp maxRaw maxCorr pUV NUV heat links floor',file=f)
 print('id end E N yp q raw corrected w secondDeriv drag',file=g)
 print('id B q0 nu phase integral dqdx deltaq',file=grav)
 print('id mode lambda end N yp w errorN errorYP errorW drift logZ logZ2',file=out)
 for i,j in enumerate(alljobs):
  seed,n,k0,km,sub,amp,N=j
  h=2*np.pi/(n*k0)
  dat=np.load(f'run{i}.npz')
  a=dat['log'];y,v=dat['q']
  u,k,d,m,m8,yp,mu,minus,plus,act,high,lo,hi,drag,heat=a.T
  E=u+k+d;err=max(abs(E-E[0]))
  t0=12 if i in range(17,22) else 200
  if t0==200:impulse(j,a,i)
  b=np.array(list(tent(a,t0)))
  for row in b:emit(g,i,*row)
  t,e,nu,p,q,raw,correct,w,dd,_=b.T
  test=raw<e/2
  five=first(t[4:],np.convolve(test.astype(int),np.ones(5),'valid')==5)
  links,floor=walls(y,h)
  assert floor<E[-1]
  emit(f,i,*j,h,E[0],err,int(max(minus)>0 and max(plus)>0),first(t,test),five,first(t,w> -1/3),w[-1],q[-1],nu[-1],p[-1],max(abs(q-raw)),max(abs(q-correct)),uv(v),uv(y**8),np.trapezoid(heat,dx=.5),links,floor)
  if i not in [2,4,6,8,22,23]:continue
  for mode in [0,1]:
   pred=np.load(f'pred{i}_{mode}.npz')
   aa=pred['a'];e0=aa[:,:3].sum(axis=1)
   for row,target in zip(tent(aa,t0),b):
    res=np.array(row)[[2,3,7]];diff=res-target[[2,3,7]]
    score=-.5*sum((diff/[.05,.005,.10])**2)
    emit(out,i,mode,pred['lam'],row[0],*res,*diff,max(abs(e0-e0[0])),score,score/4)
