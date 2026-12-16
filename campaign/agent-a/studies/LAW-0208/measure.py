"""Independent numerical recovery, dimensionless t is mass squared."""
from line import *
from scipy.special import roots_legendre
from scipy.optimize import brentq
import numpy as np
X,Y=roots_legendre(48)
old=[tuple(map(float,k)) for k in rho[3:]]
T=[];V=[]
for a,b,c,d in old:
 y=(1-a/b)**.5
 v=(X+1)*y/2
 T.extend(a/(1-v*v))
 V.extend(v*v*(c+d*v*v)*y*a*Y/(1-v*v)**2)
T=np.array(T);V=np.array(V)
def realimag(L,t):
 s=np.atleast_1d(t).astype(float)
 p=np.zeros_like(s);j=np.zeros_like(s)
 for _,u,c,d in rho[:3]:
  u,c=float(u),float(c)
  p+=c*np.log(abs((u-s)/s))
  j+=c*(s<u)
 # Stable analytic real part for old charged rows.
 for a,b,c,d in old:
  m=s>=1
  v=s[m];y=(1-a/b)**.5;h=np.sqrt(abs(1-a/v))
  w=np.arctanh(y)
  j+=np.where((s>a)&(s<b),np.sqrt(np.maximum(0,1-a/s))*(c+d*(1-a/s)),0.)
  r=2*w+np.where(v>a,h*np.log(np.abs((b-v)*a/(b*v*(y+h)**2))),-2*h*np.arctan2(y,h))
  p[m]+=c*r+d*((1-a/v)*r+2*a/v*(w-y))
 m=s<1
 p[m]+=(V/(T-s[m,None])).sum(axis=-1)
 return (float(L.c)-float(L.b)/(float(L.r)-s)-s*float(L.f/W)-s*p*float(L.co)),s*j*float(L.co)
def atom(L,a,b):
 def evalf(s):return realimag(L,s)[0][0]
 x=a+2e-13
 if evalf(x)<=0:return []  # logarithmic endpoint nearer than resolution
 z=brentq(evalf,x,b,xtol=1e-14)
 # complex-free central Richardson at high precision
 s=A(str(z));h=A('1e-26')
 d=(L.inv(s+h)-L.inv(s-h))/(2*h)
 assert d<0
 return [(z,float(-1/d))]
def setup(L):
 cuts=list(map(float,[v[1] for v in rho[2::-1]]))
 r=float(L.r)
 low=sorted([1e-12,.02,.07,.15,.22,.32,.5,.7,.85,.9,.93,.97,.999,1.,1.01,r]+cuts)
 intervals=[(a,b) for a,b in zip(low,low[1:])]+[(a,b) for a,b,_,_ in old]
 pts=[];atoms=[]
 for k,(a,b) in enumerate(intervals):
  u=np.geomspace(1e-11,.5,110);v=np.unique(np.r_[u,1-u,np.linspace(.01,.99,61)])
  t=np.unique(a+(b-a)*v)
  x,y=realimag(L,t)
  edges=[a,b]
  for i in np.nonzero(x[:-1]*x[1:]<0)[0]:
   z=brentq(lambda s:realimag(L,s)[0][0],t[i],t[i+1],xtol=1e-14)
   eps=min((z-a)*.01,(b-z)*.01,1e-6)
   if eps<1e-14:continue
   dz=abs(realimag(L,z)[1][0]*np.pi*2*eps/np.diff(realimag(L,[z-eps,z+eps])[0])[0])
   edges.append(z)
   edges.extend(z+q*dz for q in (-40,-4,-1,1,4,40) if a<z+q*dz<b)
  edges=sorted(set(edges))
  pts.extend(zip(edges,edges[1:]))
 for i,(_,b,_,_) in enumerate([tuple(map(float,rho[0]))]+old):
  if i==5 and L.f==0:continue
  end=old[i][0] if i<5 else 40+float(L.top*W/L.f)
  if L.inv(A(end))<0:atoms+=atom(L,b,end)
 return pts,atoms
def measure(L,setup,n):
 if L.f==1:return np.array([float(L.h),1.]),np.array([1.,1/16])
 pieces,atoms=setup
 x,w=roots_legendre(n)
 t=[];p=[]
 for a,b in pieces:
  s=a+(b-a)*(.5+.5*np.sin(x*np.pi/2))
  ds=(b-a)*np.pi/4*np.cos(x*np.pi/2)*w
  include=(s>a)&(s<b)
  t.extend(s[include]);p.extend(ds[include])
 t=np.array(t);u,j=realimag(L,t)
 p=np.array(p)*j/(u*u+(np.pi*j)**2)
 if atoms:
  a,b=zip(*atoms)
  t=np.r_[t,a];p=np.r_[p,b]
 return t,p
def test():
 for j in (2,4):
  for f in ('1','.5','.1','.01','0'):
   L=Line(j,f);spec=setup(L) if L.f!=1 else ([],[])
   print('model',j,f,'resolved atoms',[(round(z,9),round(w,10)) for z,w in spec[1]])
   for k in (12,24,48):
    t,p=measure(L,spec,k)
    def D(Q):return float(L.C)+(p/(t+Q)).sum()
    a=max(abs(D(Q)/float(L.D(Q))-1) for Q in (0,.25,1,4,16))
    b=abs(p.sum()/float(L.mass)-1)
    c=abs((p/t**2).sum()/float(1/L.h**2+1/A(16))-1)
    print(k,len(p),'%.4g %.4g %.6g'%(a,b,c))
if __name__=='__main__':test()
