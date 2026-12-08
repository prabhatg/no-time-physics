"""Held apparatus: trajectories, finite-beam optical phase, force balance and calorimetry."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
def field(x,g,c):
 xs=(c['s'],c['s']);ys=(c['b'],-c['b'])
 V=F=0.
 for X,Y in zip(xs,ys):
  r=((x-X)**2+Y**2)**.5
  V-=g/(2*r);F-=g*(x-X)/(2*r**3)
 return V,F

def mz(g,eta,c,d,rtol):
 hb=d['h']/(2*np.pi);K=4*np.pi/d['wavelength'];mass=d['atom_mass'];vR=hb*K/mass;T=c['T'];alpha=1+eta
 def ray(upper):
  y=np.array([c['x0'],c['v0']+vR*upper,0.,0.]);mid=0.
  for j in (0,1):
   def ode(t,y):
    pot,acc=field(y[0],g,c)
    return y[1],alpha*acc,mass*y[1]**2/(2*hb),-mass*alpha*pot/hb
   y=solve_ivp(ode,[0,T],y,rtol=rtol,atol=1e-14,method='DOP853',max_step=T/10).y[:,-1]
   if not j:mid=y[0];y[1]+=vR*(-1 if upper else 1)
  if not upper:y[1]-=vR
  return y,mid
 a,am=ray(1);b,bm=ray(0);kin=a[2]-b[2];pot=a[3]-b[3]
 laser=K*(c['x0']-am-bm+b[0]);sep=-mass*(a[1]+b[1])/(2*hb)*(a[0]-b[0])
 f=kin+pot+laser+sep
 return f,dict(upper_mid_m=am,lower_mid_m=bm,upper_end_m=a[0],lower_end_m=b[0],
               upper_exit_v=a[1],lower_exit_v=b[1],kin_diff_rad=kin,potential_diff_rad=pot,laser_rad=laser,separation_rad=sep,
               action_rad=kin+pot,loop_total_rad=f,recoil_m_s=vR)
def oscillator(g,eta,c,d,rtol):
 w=d['proof_omega'];x=d['center'];r=d['reference_x'];nu=d['clock_frequency']
 # State variables are micrometres and micrometres/s to resolve a finite-amplitude oscillator.
 y=np.array([d['initial_x']*1e6,d['initial_v']*1e6,0.,0.]);a=1+eta;beta=1-.5*eta
 for h,mu in [(c['switch'],0.),(c['duration']-c['switch'],g)]:
  def ode(t,v):
   pot,acc=field(x+v[0]*1e-6,mu,c);ref=field(r,mu,c)[0]
   return v[1],-w*w*v[0]+beta*acc*1e6,2*np.pi*nu*a*(pot-ref)/d['c']**2*1e9,-np.pi*nu*(v[1]*1e-6)**2/d['c']**2*1e9
  y=solve_ivp(ode,[0.,h],y,rtol=rtol,atol=1e-13,method='DOP853',max_step=h/8).y[:,-1]
 return y
def rigid(g,eta,c,d,rtol):
 w=d['rod_omega'];a=d['center'];l=d['rod_length'];beta=1-.5*eta
 def difference(x):return beta*(field(a+x/2,g,c)[1]-field(a-x/2,g,c)[1])
 x=brentq(lambda h:w*w*h-difference(l+h),-1e-5,1e-5,xtol=1e-20)
 ell=l+x;left=a-ell/2;right=a+ell/2;step=1e-6 if rtol<1e-10 else 2e-6;der=(difference(ell+step)-difference(ell-step))/(2*step)
 w1=np.sqrt(w*w-der);period=2*np.pi*der/(w*w1*(w+w1));p0=field(left,g,c)[0]
 # The physical coordinate is proper distance. Left-local lapse = 1+(Phi-Phi_left)/c².
 def light(z):
  red=(field(z,g,c)[0]-p0)/d['c']**2
  return -2*red/((1+red)*d['c'])*1e33
 res=quad(light,left,right,epsabs=1e-11)[0];dt=2*x/d['c']+res*1e-33
 sol=dict(extension_nm=x*1e9,period_ns=period*1e9,roundtrip_as=dt*1e18,light_residual_1e33=res)
 return sol,dict(left_m=left,right_m=right,dl_m=x,omega_loaded=w1,gradient_s2=der,
                 tension_N=d['rod_mass_each']*w*w*x/2,roundtrip_change_s=dt,lapse_correction_s=res*1e-33)
nodes,weights=leggauss(7)
@lru_cache(None)
def density(n,e):
 # Convolve the constant phase-space energy density of an independent harmonic mode.
 if e<=0:return 0.
 if n==1:return 1.
 return e/2*sum(w*density(n-1,float(e*(1-x)/2)) for x,w in zip(nodes,weights))
def calorimeter(g,eta,c,d):
 modes=d['bath_modes'];E=modes-1.;D=d['gap_kT'];kT=d['kb']*d['bath_temperature'];xp,xq=d['grain_sites']
 shift=(1+eta)*d['grain_mass']*(field(xq,g,c)[0]-field(xp,g,c)[0])/kT
 out=[]
 def dist(E,h):
  weights=[density(modes,E),density(modes,E-h)]
  return np.array(weights)/sum(weights)
 for i,p in enumerate(dist(E,D)):
  if not p:continue
  startbath=E-i*D;work=i*shift;H1=E+work
  for j,q in enumerate(dist(H1,D+shift)):
   if not q:continue
   recovered=j*shift;H2=H1-recovered
   for k,r in enumerate(dist(H2,D)):
    endbath=H2-k*D;heat=endbath-startbath
    assert abs(heat+(k-i)*D-work+recovered)<1e-12
    out.append(dict(initial=i,on_state=j,final=k,probability=p*q*r,initial_bath=startbath,final_bath=endbath,
                    first_work=work,recovered=recovered,bath_gain=heat,matter_gain=(k-i)*D,gap_shift=shift))
 def mean(k):return sum(row['probability']*row[k] for row in out)
 q=mean('bath_gain')
 return dict(excited_on=mean('on_state'),excited_final=mean('final'),first_work=mean('first_work'),recover_work=mean('recovered'),
             total_work=mean('first_work')-mean('recovered'),bath_gain=q,matter_gain=mean('matter_gain'),
             fluctuation=sum(row['probability']*(row['bath_gain']-q)**2 for row in out)),out
def apparatus(exp,g,eta,c,d,rtol=1e-12):
 if exp=='T160':
  f,r=mz(g,eta,c,d,rtol);f0,r0=mz(0.,eta,c,d,rtol);p=f-f0
  return dict(phase_rad=p,signal_re=np.cos(p),signal_im=np.sin(p),bright=(1+np.cos(p))/2),[dict(source='on',**r),dict(source='off',**r0)]
 if exp=='T161':
  y=oscillator(g,eta,c,d,rtol);z=oscillator(0.,eta,c,d,rtol);out=y-z;f=(out[2]+out[3])*1e-9
  return dict(mech_x=out[0]*1e-6/d['readout_scale'],mech_y=-out[1]*1e-6/(d['proof_omega']*d['readout_scale']),optical_nrad=f*1e9,optical_re=np.cos(f),optical_im=np.sin(f)),[dict(source=i,displacement_m=a[0]*1e-6,v_m_s=a[1]*1e-6,gravity_nrad=a[2],kinematic_nrad=a[3]) for i,a in [('on',y),('off',z)]]
 if exp=='G223':
  return (lambda x:(x[0],[x[1]]))(rigid(g,eta,c,d,rtol))
 return calorimeter(g,eta,c,d)
