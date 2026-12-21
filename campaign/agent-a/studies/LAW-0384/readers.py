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
hosts=[P([1]),P([1,3]),P([1,0,2])]
times=np.array([.25,.39,.53,.67,.72])
def sprinkle(rng,a,r):
 co=(a**4).coef
 ns=rng.poisson(K*r*co*beta(1+np.arange(len(co)),4))
 t=np.concatenate([rng.beta(i+1,4,n) for i,n in enumerate(ns)])
 y=rng.normal(size=(len(t),3))
 y*=((1-t)*rng.random(len(t))**(1/3)/np.linalg.norm(y,axis=1))[:,None]
 return np.column_stack((t,y))
def prepare(rng,a,r):
 A=sprinkle(rng,a,r);B=sprinkle(rng,a,r)
 probes=np.zeros((9,4))
 probes[:5,0]=times
 probes[5:,0]=.53;probes[5:,1]=[-.16,.16,-.20,.20]
 B=np.vstack([probes,B])
 M=np.zeros(len(B),np.int32);W=np.zeros(2,np.int32)
 n=lib.counts(len(A),A.ctypes.data,len(B),B.ctypes.data,M.ctypes.data,W.ctypes.data)
 return len(A),n,M,W
def dist(x,y,v):
 # Use equal-epoch symmetry and pool the 2 observed volumes.
 n=(x+y)/2
 if n<=0 or v>=n or v==0:raise ValueError('saturation')
 return n**(1/3)*brentq(lambda u:1-.75*u+u**3/16-v/n,0,2)
def estimate(M,W,N,r):
 t=np.cbrt(M/N)
 if np.any(np.diff(t[:5])<=0) or t[0]<.12 or t[4]>.85:raise ValueError('epochs')
 ds=[dist(M[i]/N,M[i+1]/N,w/N) for w,i in zip(W,[5,7])]
 g=2048
 x=t[9:];x=x[x<=.93]
 hist=np.bincount(np.rint(g*x).astype(int),weights=1/(K*r*(1-x)**3),minlength=g+1)*g
 smooth=gaussian_filter1d(hist,.04*g,mode='constant',truncate=5)
 grid=np.arange(g+1)/g
 def a(z):return np.interp(z,grid,smooth)**.25
 if min(a(t[:5]))<=0:raise ValueError('empty')
 return read(t[:5],ds,a)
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
 return np.array([(B-A)/(D-A),ds[0]/(D-A),ds[1]/(D-A),avg(A,D,a)*(D-A),a(C)*ds[0],a(D)/a(A),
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
def trial(item):
 i,r,k=item
 rng=np.random.default_rng([384,i,r,k])
 na,n,M,W=prepare(rng,hosts[i],r)
 try:y=estimate(M,W,n,r)
 except ValueError:y=np.full(12,np.nan)
 return [i,r,k,na,len(M)-9,n,*M[:9],*W,*y]
def fmt(v):return ' '.join('%.6g'%x for x in v)
if __name__=='__main__':
 items=[(i,r,k) for i in range(3) for r in (2000,32000) for k in range(32)]
 with ProcessPoolExecutor(max_workers=min(os.cpu_count() or 1,4)) as ex:
  rows=list(ex.map(trial,items,chunksize=2))
 with open('trials.tsv','w') as f:
  print('host r trial nA nB minima t0 t1 t2 t3 t4 left32 right32 left40 right40 share32 share40'.replace(' ','\t'),*names,'longer','wider',sep='\t',file=f)
  for row in rows:print(*row[:17],*['%.7g'%x for x in row[17:]],sep='\t',file=f)
 print(*names,'longer wider')
 for i,a in enumerate(hosts):
  tar=reference(a)
  print('truth',i,fmt(tar))
  for r in (2000,32000):
   R=np.array([v for v in rows if v[:2]==[i,r]])
   Y=R[:,17:]
   err=abs(Y/tar-1);err[~np.isfinite(err)]=np.inf
   ok=err[:,:10]<np.array([.05]*7+[.01,.01,.05])
   print('host rate',i,r,'mean count A B minima',fmt(R[:,3:6].mean(0)))
   print('medianAbs',fmt(np.median(err,axis=0)))
   print('rms',fmt(np.sqrt(np.mean(err**2,axis=0))))
   print('passes',*ok.sum(0),'joint',ok.all(1).sum(),'order',*(Y[:,10:]>1).sum(0),'invalid',np.isnan(Y[:,0]).sum())
