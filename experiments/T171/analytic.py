"""Mass-weighted normal-mode mechanics; Weyl displacement and thermal characteristic."""
import numpy as np
from scipy.special import eval_laguerre,gammaln
from common import weights
def motion(c,ideal=False,rigid=False):
 if rigid:
  w=np.array([(c['k']/c['m'])**.5]);V=np.array([[1.],[0.]]);mass=np.diag([c['m']**-.5,0.])
 else:w,V,mass=weights(c)
 coupling=V.T@mass@np.array([1.,-1.]);q=np.zeros_like(w);p=np.zeros_like(w);A=W=0.;zs=[]
 for h,f in c['pulses']:
  prev=mass@V@q
  if ideal:
   # Apply all impulse at segment midpoint. Free rotation before/after.
   co=np.cos(w*h/2);si=np.sin(w*h/2);q,p=co*q+si*p/w,-w*si*q+co*p
   A+=.5*f*h*(coupling@q);before=.5*(p@p);p=p+f*h*coupling;W+=.5*(p@p)-before
   q,p=co*q+si*p/w,-w*si*q+co*p
  else:
   co=np.cos(w*h);si=np.sin(w*h);u=f*coupling/(w*w)
   qint=u*h+(q-u)*si/w+p*(1-co)/(w*w)
   A+=.5*f*(coupling@qint);q,p=u+(q-u)*co+p*si/w,-w*(q-u)*si+p*co
  loc=mass@V@q;vel=mass@V@p
  if not ideal:W+=f*((loc-prev)@np.array([1.,-1.]))
  zs.append(dict(x=loc[0],support=loc[1],v=vel[0],support_v=vel[1],relative=loc[0]-loc[1],signed_action=A,work=W))
 return w,q,p,A,W,zs
def coherence(c,chi,theta,factor=1.,ideal=False):
 w,q,p,A,_,_=motion(c,ideal=ideal);b2=chi*(p*p/w+w*q*q)/2*factor**2
 n=1/np.expm1(w/(chi*theta));z=np.exp(1j*chi*A*factor**2-(n+.5)@b2)
 return z,chi*A*factor**2,n,b2
def distribution(nbar,b2,n=90):
 r=np.arange(n)
 if nbar<1e-9:return np.exp(-b2+r*np.log(max(b2,1e-300))-gammaln(r+1))
 return (nbar/(1+nbar))**r/(1+nbar)*np.exp(-b2/(1+nbar))*eval_laguerre(r,-b2/(nbar*(1+nbar)))
def calorimeter(c,chi,d,ideal=False):
 w,q,p,A,W,_=motion(c);_,_,n,b2=coherence(c,chi,d['temperature_energy']);rho=distribution(n[0],b2[0]);N=np.arange(len(rho))
 assert abs(sum(rho)-1)<1e-10
 g=d['receiver_coupling_time'];hot=c['bath_excited'];eq=w[0]/chi
 if ideal:up=(1-hot)*(1-rho[0]);down=hot
 else:
  up=(1-hot)*(rho@np.sin(g*np.sqrt(N))**2);down=hot*(rho@np.sin(g*np.sqrt(N+1))**2)
 Q=eq*(up-down);var=eq**2*(up+down)-(Q*Q)
 return dict(drive_work=W,absorption=up,emission=down,calorimeter_heat=Q,bath_variance=var,residual_material=W-Q,final_detector_excited=hot+up-down)
