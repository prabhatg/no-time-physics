"""Coordinates stop at prepare. Reader gets counts, intersections, density and probe labels."""
import numpy as np, ctypes as ct, os
from math import pi,sin,cos,sqrt
from scipy.special import beta
from scipy.optimize import brentq
from scipy.integrate import solve_ivp,quad
from scipy.ndimage import gaussian_filter1d
from numpy.polynomial import Polynomial as P
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
K=4*pi/3
lib=ct.CDLL(os.environ['CONES'])
lib.counts.argtypes=[ct.c_int,ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_void_p]
names=['time','span32','span40','proper','length','redshift','H03','cross','tail','mass']
from scipy.special import betainc,betaincinv
from scipy.stats import t as student
from math import comb
times=np.array([1/3,4/9,5/9,2/3,.72])
def sprinkle(rng,b,N,cut):
 h=min(1,(60/N)**(1/(b+4))) if cut else 1
 q=betainc(b+1,4,h)
 t=betaincinv(b+1,4,rng.random(rng.poisson(N*q))*q)
 y=rng.normal(size=(len(t),3))
 y*=((1-t)*rng.random(len(t))**(1/3)/np.linalg.norm(y,axis=1))[:,None]
 return np.column_stack((t,y))
def prepare(rng,b,N,L):
 A=sprinkle(rng,b,N,True);B=sprinkle(rng,b,L,False)
 probes=np.zeros((11,4))
 probes[:5,0]=times
 probes[5:,0]=.5;probes[5:,1]=[-.16,.16,-.20,.20,-.40,.40]
 B=np.vstack([probes,B])
 M=np.zeros(len(B),np.int32);W=np.zeros(3,np.int32)
 n=lib.counts(len(A),A.ctypes.data,len(B),B.ctypes.data,M.ctypes.data,W.ctypes.data)
 return len(A),n,M,W
def dist(x,y,v):
 # Use equal-epoch symmetry and pool the 2 observed volumes.
 n=(x+y)/2
 if n<=0 or v>=n or v==0:raise ValueError('saturation')
 return n**(1/3)*brentq(lambda u:1-.75*u+u**3/16-v/n,0,2)
def estimate(M,W,N,r):
 fail=np.full(14,np.nan)
 if not N:return fail
 t=np.cbrt(M/N)
 ds=[]
 for w,i in zip(W,[5,7,9]):
  try:ds.append(dist(M[i]/N,M[i+1]/N,w/N))
  except ValueError:ds.append(np.nan)
 fail[12:]=ds[2],t[0]
 if ds[0]>0:fail[11]=ds[1]/ds[0]
 if t[3]>t[0]:fail[1:3]=np.array(ds[:2])/(t[3]-t[0])
 if np.any(np.diff(t[:5])<=0) or t[0]<.12 or t[4]>.85:return fail
 g=2048
 x=t[11:];x=x[x<=.93]
 hist=np.bincount(np.rint(g*x).astype(int),weights=1/(K*r*(1-x)**3),minlength=g+1)*g
 smooth=gaussian_filter1d(hist,.04*g,mode='constant',truncate=5)
 grid=np.arange(g+1)/g
 def a(z):return np.interp(z,grid,smooth)**.25
 if min(a(t[:5]))<=0:return fail
 fail[:12]=read(t[:5],ds,a)
 fail[4]=a(np.cbrt((M[5]+M[6])/(2*N)))*ds[0]
 return fail
nodes,weights=np.polynomial.legendre.leggauss(64)
u=(nodes+1)/2;weights=weights/2
def read(t,ds,a):
 A,B,C,D,E=t
 def avg(l,h,f):return weights@f(l+(h-l)*u)
 def W(l,h):return (weights*(6*u*(1-u)))@a(l+(h-l)*u)**4
 def J(v):
  x=(A+D)/2
  return avg(x-(D-A)*v/2,x+(D-A)*v/2,lambda y:a(y)**2)
 dt=(D-A)/256
 f=0.;p=1.
 for w in 2*a(A+dt*(np.arange(256)+.5)):
  s,c=sin(w*dt),cos(w*dt)
  f,p=c*f+s*p/w,-w*s*f+c*p
 return np.array([(B-A)/(D-A),ds[0]/(D-A),ds[1]/(D-A),avg(A,D,a)*(D-A),a(.5)*ds[0],a(D)/a(A),
   a(A)*a(D)/sqrt(W(A,D)),sqrt(W(A,D)*W(B,C)/(W(A,C)*W(B,D))),J(.9)/J(.3),f/(D-A),
   (E-A)/(D-A),ds[1]/ds[0]])
def reference(a):
 q=read(times,[.32,.40],a)
 x,y=times[[0,3]]
 p=solve_ivp(lambda t,z:[z[1],-4*a(t)**2*z[0]],[x,y],[0.,1.],rtol=2e-12,atol=1e-14)
 assert abs(q[9]-p.y[0,-1]/(y-x))<3e-6
 q[9]=p.y[0,-1]/(y-x)
 # independent integration with physical radius and unnormalized moments
 def raw(i,j):
  l,h=times[[i,j]]
  I=quad(lambda t:(t-l)*(h-t)*a(t)**4,l,h)[0]*6/(h-l)**3
  return a(l)*a(h)/sqrt(I)
 assert abs(q[7]-raw(0,2)*raw(1,3)/raw(0,3)/raw(1,2))<1e-12
 return q
def impulse(p):
 coeff=[]
 for j in range(0,4*p+1,2):
  def f(u):
   return 96*comb(4*p,j)*(1+u)**(4*p-j)*min(u,1-u)**(j+3)/((j+1)*(j+3))
  coeff.append(quad(f,0,1,points=[.5])[0])
 return P(coeff)(P([1,-9/sqrt(pi*32000/24)]))
def trial(item):
 p,e,k=item
 N=2**e;L=min(N,32768);b=4*p
 na,n,M,W=prepare(np.random.default_rng([385,p,e,k]),b,N,L)
 y=estimate(M,W,n,L/(K*3**b*beta(b+1,4)))
 rng=np.random.default_rng([385,p,e,k,1])
 x=rng.uniform(0,2,8192)
 q=np.count_nonzero(rng.poisson(x*x*impulse(p)(x))==0)
 raw=4*2**p/sqrt(pi)*q/8192
 return [p,e,k,na,len(M)-11,n,*M[:11],*W,q,*y,raw,raw/y[6]]
def fmt(v):return ' '.join('%.7g'%x for x in v)
if __name__=='__main__':
 items=[(p,e,k) for p in (1,2) for e in (12,16,20,24) for k in range(32)]
 with ProcessPoolExecutor(max_workers=4) as ex:rows=list(ex.map(trial,items,chunksize=2))
 names+=['longer','wider','lens80','age0','raw','corrected']
 with open('trials.tsv','w') as f:
  print(*'p e trial A_kept B minima t0 t1 t2 t3 t4 l32 r32 l40 r40 l80 r80 s32 s40 s80 empty'.split(),*names,sep='\t',file=f)
  for row in rows:print(*row[:21],*['%.8g'%x for x in row[21:]],sep='\t',file=f)
 with open('stats.tsv','w') as f:
  print('p e name truth valid mean low95 high95 sd q10 median q90 medianAbsRelAll passes'.replace(' ','\t'),file=f)
  for p in [1,2]:
   ref=reference(P([0,3])**p)
   W=impulse(p)
   raw=2**p/sqrt(W(0))
   assert abs(raw-sqrt([0,140/201,2640/7181][p]))<1e-12
   finite=quad(lambda x:np.exp(-x*x*W(x)),0,2)[0]*2*2**p/sqrt(pi)
   print('truth',p,fmt(ref),'raw finite',fmt([finite]))
   for e in [12,16,20,24]:
    Z=np.array([v for v in rows if v[:2]==[p,e]])
    print(p,e,'minima',fmt([Z[:,5].mean()]),'zero shared',*(Z[:,17:20]==0).sum(0),'invalid epochs',np.isnan(Z[:,21]).sum())
    joint=np.ones(32,bool)
    for j,(name,truth) in enumerate(zip(names,[*ref,.80,1/3,raw,1])):
     y=Z[:,21+j]
     v=y[np.isfinite(y)];n=len(v)
     ok=abs(y-truth)<.03 if j>=14 else abs(y/truth-1)<(.01 if j in [7,8] else .05)
     if j<10 or j==15:joint &= ok
     m=np.mean(v) if n else np.nan
     sd=np.std(v,ddof=1) if n>1 else np.nan
     err=student.ppf(.975,n-1)*sd/sqrt(n) if n>1 else np.nan
     q=np.quantile(v,[.1,.5,.9]) if n else [np.nan]*3
     with np.errstate(invalid='ignore'):loss=np.median(np.where(np.isfinite(y),abs(y/truth-1),np.inf))
     print(p,e,name,'%.7g'%truth,n,*fmt([m,m-err,m+err,sd,*q,loss]).split(),ok.sum(),file=f,sep='\t')
    print('joint',joint.sum())
