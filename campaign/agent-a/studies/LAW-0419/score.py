import numpy as np
from scipy.linalg import solveh_banded
from scipy.special import sici,ndtri,ndtr
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,exp,hypot,sqrt
from layout import sites
tp=5.391247e-44
c=299792458.
def fmt(*x):return ' '.join('%.9g'%q for q in x)
def stats(X,Y,solve,label,k=0.,back=None):
 if back is not None:
  w=solve(back)
  X=X-back*((X@w)/(back@w))
 W=solve(X)
 sd=1/sqrt(X@W)
 fit=(Y@W)*sd**2
 def sig(a):return hypot(sd,k*a)
 def loglr(a):return .5*((fit/sd)**2-((fit-a)/sig(a))**2)+np.log(sd/sig(a))
 z,b=ndtri(.95),ndtri(.9)
 def thresh(a):return (a-z*sd)/sig(a)
 a90=brentq(lambda x:thresh(x)-b,0,200*sd,xtol=1e-18)
 up=max(0,brentq(lambda x:x-fit-z*sig(x),-100*sd,100*sd,xtol=1e-18))
 # Integrate in scale units so that very narrow alternatives are resolved.
 assert k or fit/sd<10
 bf=sd*quad(lambda t:exp(loglr(t*sd)),0,min(1/sd,45),epsabs=1e-12)[0]
 print(label,'fit sd z upper95 A90 logLR1 uniformBF power1',fmt(fit,sd,fit/sd,up,a90,loglr(1),bf,ndtr(thresh(1))))
 return fit,sd,up
def holo():
 f,_,_,y,im,v=np.loadtxt('holo.csv',delimiter=',').T
 L=39.06
 x=2*pi*1.e6*f*2*L/c
 si,ci=sici(x)
 H=(si-1j*(np.euler_gamma+np.log(x)-ci))/x
 mark=8/15*tp*L**2*abs(H)**2
 cov=np.zeros((2,len(f)));cov[1]=v
 cov[0,1:]=np.where(np.diff(f)<.00572214,.0287*np.sqrt(v[1:]*v[:-1]),0)
 solve=lambda t:solveh_banded(cov,t)
 print('Holometer n chi0',len(y),fmt(y@solve(y)))
 main=stats(mark,y,solve,'Holo',.1)
 assert np.allclose(main,[.111803799,.115234324,.308001096],rtol=1e-7,atol=0)
 stats(mark,im,solve,'Imag',.1)
 stats(mark,y,solve,'offset',.1,np.ones_like(mark)*1e-41)
 stats(mark,y,lambda t:solve(t)/(y@solve(y)/len(y)),'scatter',.1)
 stats(mark,y,solve,'old shear projected',.1,(np.sin(x/2)/(x/2))**2*1.e-41)
 return main
def overlap(pair,f,n):
 # uniform sphere quadrature around the baseline; TT projector contraction
 (a,A),(b,B)=[tuple(np.asarray(i) for i in sites[k]) for k in pair]
 r=a-b
 h=r/np.linalg.norm(r)
 k=np.cross(h,[0,0,1]);k/=np.linalg.norm(k)
 l=np.cross(h,k)
 u,w=np.polynomial.legendre.leggauss(n)
 phi=2*pi*np.arange(12)/12
 p=u[:,None,None]*h+np.sqrt(1-u**2)[:,None,None]*(np.cos(phi)[:,None]*k+np.sin(phi)[:,None]*l)
 P=np.eye(3)-p[:,:,:,None]*p[:,:,None,:]
 tr=lambda x:np.trace(x,axis1=-2,axis2=-1)
 F=(2*tr(A@P@B@P)-tr(A@P)*tr(B@P)).mean(axis=1)
 v=F*w*1.25
 assert abs(v.sum()-2*tr(A@B))<1e-10
 return 2*tr(A@B),np.cos(2*pi*np.outer(f,u)*np.linalg.norm(r)/c)@v
def gw():
 for key in ['O4a_HL','O3_HL','O3_HV','O3_LV','h','l']:
  arr=np.array([line.split()[1:] for line in open('gw.txt') if line.split()[0]==key],float).T
  if len(key)==1:
   a=arr[1];print('ASD',key,'median, model, median power budget',fmt(np.median(a),sqrt(8*tp/15),np.median(a*a)/(8*tp/15)))
   continue
  f,y,e=arr
  g0,g=overlap(key[-2:],f,48)
  assert np.max(abs(g-overlap(key[-2:],f,24)[1]))<2e-13 and np.min(abs(g))>1e-7
  H0=67900/3.085677581491367e22
  factor=g*3*H0**2/(10*pi*pi*f**3)
  y=y*factor;err=e*abs(factor)
  solve=lambda x:x/err**2
  t=np.full_like(f,8/15*tp*g0)
  print(key,len(f),'gamma0 first last, null chi2',fmt(g0,g[0],g[-1],y@solve(y)))
  ans=stats(t,y,solve,key)
  if key=='O4a_HL':
   stats(t,y,lambda x:solve(x)*.25,'doubleSD')
   stats(t,y,solve,'tensor-background projected',0,factor*(f/25)**(2/3))
   stats(t,y,solve,'linear strain tilt projected',0,t*(f-40)/10)
   main=ans
 return main
if __name__=='__main__':holo();gw()
