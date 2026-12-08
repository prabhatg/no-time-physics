"""Perturbative path integral, piecewise forced oscillator, analytic tide and DOS."""
import math
import numpy as np
from scipy.integrate import quad
from common import strength
def phi(x,mu,c):return -mu/np.hypot(x-c['s'],c['b'])
def accel(x,mu,c):
 y=c['s']-x;return mu*y/(y*y+c['b']**2)**1.5
def grad(x,mu,c):
 y=x-c['s'];b=c['b'];return mu*(2*y*y-b*b)/(y*y+b*b)**2.5
def interferometer(mu,eta,c,d):
 hbar=d['h']/(2*np.pi);k=4*np.pi/d['wavelength'];m=d['atom_mass'];recoil=hbar*k/m;T=c['T']
 def paths(t):
  x=c['x0']+c['v0']*t;return x+recoil*min(t,T),x+recoil*max(0,t-T)
 def phase_rate(t):
  a,b=paths(t)
  return -(1+eta)*m/hbar*(phi(a,mu,c)-phi(b,mu,c))
 f=sum(quad(phase_rate,j*T,(j+1)*T,epsabs=1e-12)[0] for j in (0,1))
 return {'phase_rad':f,'signal_re':np.cos(f),'signal_im':np.sin(f),'bright':(1+np.cos(f))/2}
def driven(mu,eta,c,d):
 omega=d['proof_omega'];a=d['center'];x=d['initial_x'];v=d['initial_v'];nu=d['clock_frequency'];dt=c['duration'];r=d['reference_x']
 gain=1-.5*eta;alpha=1+eta;phi_int=0.
 for h,amp in [(c['switch'],0.),(dt-c['switch'],mu)]:
  g=gain*accel(a,amp,c);x_eq=g/omega**2;A=x-x_eq;B=v/omega;w=omega
  def position(t):return x_eq+A*np.cos(w*t)+B*np.sin(w*t)
  def vel(t):return w*(-A*np.sin(w*t)+B*np.cos(w*t))
  phi_int+=quad(lambda t:alpha*(phi(a+position(t),amp,c)-phi(r,amp,c))-.5*vel(t)**2,0.,h,epsabs=1e-22)[0]
  x,v=position(h),vel(h)
 return x,v,2*np.pi*nu*phi_int/d['c']**2
def rod(mu,eta,c,d):
 a=d['center'];l=d['rod_length'];w=d['rod_omega'];gain=1-.5*eta
 l1=a-l/2;l2=a+l/2;da=accel(l2,mu,c)-accel(l1,mu,c)
 slope=gain*(grad(l1,mu,c)+grad(l2,mu,c))/2;dl=gain*da/(w*w-slope)
 period=np.pi*slope/w**3
 residual=2*quad(lambda x: (phi(l1,mu,c)-phi(x,mu,c))/d['c']**3,l1,l2,epsabs=1e-47)[0]
 return {'extension_nm':dl*1e9,'period_ns':period*1e9,'roundtrip_as':(2*dl/d['c']+residual)*1e18,'light_residual_1e33':residual*1e33}
def thermal(mu,eta,c,d,canonical=False):
 kT=d['kb']*d['bath_temperature'];x0,x1=d['grain_sites']
 dg=(1+eta)*d['grain_mass']*(phi(x1,mu,c)-phi(x0,mu,c))/kT
 gap=d['gap_kT'];s=d['bath_modes'];E=s-1
 def population(e,h):
  if canonical:return 1/(1+math.exp(h))
  a=max(0.,e-h)**(s-1);b=max(0.,e)**(s-1);return a/(a+b)
 p=population(E,gap);occ=work=back=final=heat=heat2=0.
 for i,pi in enumerate((1-p,p)):
  if not pi:continue
  e=E+i*dg;u=population(e,gap+dg)
  for j,pj in enumerate((1-u,u)):
   if not pj:continue
   e1=e-j*dg;u1=population(e1,gap)
   for k,pk in enumerate((1-u1,u1)):
    pr=pi*pj*pk;dq=(i-j)*dg+(i-k)*gap
    occ+=pr*j;final+=pr*k;work+=pr*i*dg;back+=pr*j*dg;heat+=pr*dq;heat2+=pr*dq*dq
 return dict(excited_on=occ,excited_final=final,first_work=work,recover_work=back,total_work=work-back,bath_gain=heat,matter_gain=(final-p)*gap,fluctuation=heat2-heat**2)
def forecast(exp,k,eta,c,d,model):
 mu=strength(k,d)
 if exp=='T160':return interferometer(mu,eta,c,d)
 if exp=='T161':
  x,v,f=driven(mu,eta,c,d);x0,v0,f0=driven(0.,eta,c,d);u=(x-x0)/d['readout_scale'];vv=-(v-v0)/(d['proof_omega']*d['readout_scale']);df=f-f0
  return dict(mech_x=u,mech_y=vv,optical_nrad=df*1e9,optical_re=np.cos(df),optical_im=np.sin(df))
 if exp=='G223':return rod(mu,eta,c,d)
 return thermal(mu,eta,c,d,canonical=model=='canonical')
