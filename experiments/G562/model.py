"""Tree-level neutrino-electron scattering using separate lab and CM calculations."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
TITLE={'T498':'First registered weak scatter in a finite antineutrino pulse train','G560':'Recoil calorimeter tails on a telescope-selected scattering cohort','T499':'An energy-resolved flavor clock read by weak scattering','G561':'Electron-mass interference at fixed forward weak scattering','G562':'Joint recoil-energy and electron-angle acceptance'}
DETAIL={
'T498':'Turn the source between electron neutrinos and antineutrinos, vary its energy and stop the experiment after N packets. Score at least one registered electron scatter before the packet budget ends. The rival does not exchange left/right couplings on the antineutrino line; it matches every neutrino calibration.',
'G560':'Collimate the recoil into a narrow known kinetic-energy region with an independent kinematic telescope and measure the calorimeter tag conditional on this region. The rival replaces Gaussian readout noise by two-point noise with identical mean and variance. It matches an independent monoenergetic calibration of those two moments. Both the trigger denominator and vetoes are retained.',
'T499':'Launch a two-line electron-flavor mixture through a prescribed flavor phase gate. Read the electron-scatter count from the mixture. The candidate retains the joint line identity between phase evolution and scattering. The rival sends the line-averaged flavor probabilities into both energy-dependent scattering rates. Both match zero exposure and a monochromatic calibration.',
'G561':'Scan low electron-neutrino energies and count recoils above the programmed positive threshold. A rival flips the relative sign of left and right amplitudes, retaining their measured squares and exact forward differential cross section. The mass-dependent interference term gives a distinct held-out shape.',
'G562':'Set both an energy threshold and an angular aperture on a single electron recoiling from a muon-flavor neutrino. Count joint positives per interaction. The rival multiplies the exact separate marginal acceptances, matching the jointly open control.'}
CAL="The supplied weak Fermi contact interaction fixes overall normalization. Independently set sin²θW=0.23 and calibrate column exposure to 0.68 in units 2GF²me²/π. Electron-flavor couplings are gL=0.73, gR=0.23, while muon flavor has gL=−0.27, gR=0.23. A monoenergetic line fixes detector offset and fractional resolution. For T499 the vacuum phase law is independently specified."
METHOD="A lab-energy calculation integrates the differential spectrum over kinetic energy T. The benchmark separately constructs CM four-momenta, boosts the final particles to the lab, contracts Lorentz scalars for the two chiral terms and the mass-interference term, and integrates over CM direction using Gauss–Legendre nodes. Both impose the same Fermi contact amplitude and instrument. The reference uses two angular resolutions."
ASSUME="A free electron target initially at rest, low-energy four-fermion interaction, tree level, electron mass as energy unit, prescribed weak mixing angle and Fermi strength, c=ℏ=1; no binding, radiative corrections or measured data. T498 counts pulses of prescribed energy and uses a supplied finite packet sequence. T499 uses an externally imposed vacuum phase and baseline-over-energy law. Neither charge rate, length standard, G nor autonomous elapsed time is derived."
SOURCE="https://arxiv.org/abs/hep-ph/0403168"
def fixtures(eid):
 return [dict(index=i,e=e,x=x,N=n,anti=(i>0 and i!=5),frac=.12+(i%3)*.018) for i,(e,x,n) in enumerate([(1.,0.,1),(.31,.7,3),(.66,1.6,4),(1.25,2.4,5),(2.85,4.0,3),(.47,5.2,6),(4.6,6.8,2),(1.75,8.2,7)])]
def integrate(e,flavor,anti,raw,depth,mode,case,rival=False):
 L=.73 if flavor=='e' else -.27; R=.23
 if anti and not(rival and mode=='T498'):L,R=R,L
 interference=-1 if rival and mode=='G561' else 1
 end=2*e*e/(1+2*e);index=case['index'];frac=case['frac']
 def channels(T,mu):
  if mode=='G560':
   center=.63*end;sigma=frac*end;telescope=np.exp(-.5*((T-center)/(.28*sigma))**2)
   # Gaussian and two-point laws share the zero-moment calibration. Case 0
   # uses a fully open discriminator and directly checks this equality.
   off=[-9.,.56,.78,-.7,.72,.65,-.75,.9][index]*sigma
   threshold=center+off
   return telescope*(ndtr((T-threshold)/sigma) if not rival else (.5*((T+sigma>threshold).astype(float)+(T-sigma>threshold).astype(float)))),telescope
  if mode=='G562':
   if index==0:return np.ones_like(T),np.ones_like(T)
   return ndtr((T-.51*end)/(.07*end)),ndtr((mu-(1+1/e)*math.sqrt(.57*end/(.57*end+2)))/.035)
  if mode=='G561':return ndtr((T-(.48 if index else -.9)*end)/(.08*end)),np.ones_like(T)
  return ndtr((T-(.22 if index else -.9)*end)/(.10*end)),np.ones_like(T)
 if raw:
  z,ww=np.polynomial.legendre.leggauss(96 if depth==1024 else 192)
  sq=math.sqrt(1+2*e);pc=e/sq;ec=(1+e)/sq;boost=e/(1+e);gm=(1+e)/sq
  # Coordinates (energy, transverse x, longitudinal z); m=1 and c=1.
  kout=np.array([gm*pc*(1+boost*z),pc*np.sqrt(1-z*z),gm*pc*(z+boost)])
  pout=np.array([gm*(ec-boost*pc*z),-pc*np.sqrt(1-z*z),gm*(-pc*z+boost*ec)])
  dot=lambda a,b:a[0]*b[0]-a[1]*b[1]-a[2]*b[2]
  kin=[e,0.,e];pin=[1.,0.,0.]
  rho=(L**2*dot(kin,pin)*dot(kout,pout)+R**2*dot(kin,pout)*dot(kout,pin)-interference*L*R*dot(kin,kout))/e**2
  T=pout[0]-1;mu=pout[2]/np.sqrt(pout[1]**2+pout[2]**2);a,b=channels(T,mu)
  factor=end*ww*rho/2
  return np.array([np.sum(factor*y) for y in [np.ones_like(a),a,b,a*b]])
 def read(T,k):
  T=np.array(T)
  mu=(1+1/e)*np.sqrt(T/(T+2))
  a,b=channels(T,mu)
  rho=L*L+R*R*(1-T/e)**2-interference*L*R*T/e**2
  return float(rho*[1.,a,b,a*b][k])
 points=[]
 if mode=='G560' and rival:
  center=.63*end;sig=frac*end;off=[-9.,.56,.78,-.7,.72,.65,-.75,.9][index]*sig
  points=[p for p in [center+off-sig,center+off+sig] if 0<p<end]
 return np.array([quad(lambda T:read(T,k),0,end,points=points,epsabs=1e-12,epsrel=1e-11,limit=100)[0] for k in range(4)])
def vals(eid,r,raw=False,rival=False,depth=4096):
 e=r['e'];index=r['index']
 def cross(energy,flavor,anti=False):
  return integrate(energy,flavor,anti,raw,depth,eid,r,rival)
 if eid=='T499':
  es=[e*.60,e*1.64];w=np.array([.43,.57])
  surv=np.array([1-.82*math.sin(r['x']/(2*z))**2 for z in es])
  if rival:surv=np.full(2,np.dot(w,surv))
  rate=0.
  for z,wt,p in zip(es,w,surv):
   for ty,prob in [('e',p),('mu',1-p)]:
    total,tag,_,_=cross(z,ty)
    rate+=wt*prob*(-math.expm1(-.68*total))*tag/total
  return rate,1.
 total,a,b,ab=cross(e,'mu' if eid=='G562' else 'e',r['anti'] if eid=='T498' else False)
 if eid=='T498':
  one=-math.expm1(-.68*total)*a/total
  return 1-(1-one)**r['N'],1.
 if eid=='G560':return a/total,b/total
 if eid=='G562':return a*b/total**2 if rival else ab/total,1.
 return a/total,1.
def reduced(eid,r,rival=False):a,b=vals(eid,r,rival=rival);return a/b
def records(eid,r,fineness=4096):return [vals(eid,r,raw=True,depth=fineness)]
