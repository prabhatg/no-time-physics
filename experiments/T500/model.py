"""Recoil-displaced two-level transition in a trapped material; oscillator energy in reference gap units."""
import math
import numpy as np
from scipy.linalg import expm
TITLE={'T500':'A bound transition clocks the signed recoil phase between weak pulses','G563':'A resolved absorption line distinguishes discrete recoil from a mean shift','T501':'A trapped emitter selects the phase of a separately trapped absorber clock','G564':'Resolved red and blue recoil records test thermal detailed balance','T502':'A finite temporal-mode and ground-state reunion detects inter-sideband coherence'}
DETAIL={
'T500':'Issue coherent weak transition pulses separated by an independently set trap phase and read one matter-clock Ramsey port. The rival preserves the calibrated magnitude of the oscillator recoil correlation but discards its imaginary phase. It agrees in the zero-duration and zero-recoil limits.',
'G563':'Scan a Lorentzian energy analyzer across the discrete recoil-shifted transition at zero temperature. Read the accepted fraction. The rival concentrates the whole recoil spectrum at its independently correct mean energy shift, and matches the zero-coupling line and the spectral centroid.',
'T501':'Prepare separate cold emitting and absorbing oscillator sites with unequal trap spacings. Match their emitted and absorbed transition lines using a calibrated finite-width filter. After absorption a local Ramsey clock acquires a phase proportional to the absorber phonon number. Read its + port conditional on an accepted event. The rival carries the correct total line transmission but uses the unconditional absorber phonon distribution to predict the clock. This is a frequency-resolved sequential exchange in weak excitation.',
'G564':'Prepare a known thermal material state, then separately select the first red or blue energy sideband of the same transition. Score the signed red-minus-blue count per incident recoil transition with both endpoint registers retained. A symmetric-noise rival is even given the correct total weight of the two first sidebands but splits them evenly. It matches the unsigned sideband calibration.',
'T502':'An engineered coherent timer controls an opposite pair of transition-conditioned impulses separated by an interval in [0,T]. Recombine the timer in its prepared mode and project the oscillator back onto its ground state. The rival reads and discards the intermediate phonon index, eliminating the interference terms in the joint recovery. It matches the no-recoil timing control for every linewidth and detuning.'}
CAL="At zero temperature a single recoil kick with known sign calibrates η through P(no phonon)=exp(−η²); one calibration at η=0.5 gives exp(−0.25). The oscillator gap sets one unit of angular frequency, the material transition is zero-detuned in the absence of recoil, and independent calibration fixes analyzer linewidth, pulse phase and absorber dispersive phase per phonon."
METHOD="Forecast: a thermal characteristic function is expanded as the difference of two independent Poisson counts with means η²(n̄+1) and η²n̄. This yields signed sideband weights with phase exp(−ilωt). Benchmark: construct the oscillator displacement exp[iη(a+a†)] in finite Fock bases and sum explicit transitions from a normalized thermal state. T502 also integrates the coherent timer projection numerically at two quadrature resolutions. The models share the same two-level recoil operator, preparations, and detector conventions."
ASSUME="An effective bound two-level transition coupled to radiation through D(iη) times the transition operator, a one-dimensional harmonic recoil mode, supplied gap, recoil parameter, external pulse timing, weak excitation, ideal selection rules and specified spectral response. ℏ=1. In the two-site case the linewidth and the local dispersive clock coupling are supplied; no microscopic nuclear matrix element, isotope-specific lifetime, mode generation or absolute distance is predicted. This is a conditional model of recoilless/resolved-sideband spectroscopy applicable to bound transitions, including engineered atomic analogues. It supplies neither a weak decay rate nor a derivation of gravity."
SOURCE="https://doi.org/10.1103/PhysRevA.36.428"
def fixtures(eid):
 return [dict(index=i,eta=a,time=t,delta=d,phase=ph,thermal=n) for i,(a,t,d,ph,n) in enumerate([(0,.30,0,0,0),(.44,.70,-.35,1.2,.22),(.75,1.6,.85,-.8,.33),(.96,2.7,1.9,1.1,.48),(1.12,3.9,1.15,-1.3,.64),(1.23,5.1,.24,1.4,.28),(.83,6.3,2.65,-.9,.71),(1.04,7.45,1.45,.7,.53)])]
def sidebands(eta,temp,raw=False,depth=4096):
 if raw:
  n=28 if depth==1024 else 48
  a=np.diag(np.sqrt(np.arange(1,n)),1)
  op=expm(1j*eta*(a+a.T))
  p=(temp/(1+temp))**np.arange(n) if temp else np.r_[1.,np.zeros(n-1)]
  p/=sum(p)
  b=abs(op)**2*p[None,:]
  labels=np.arange(-n+1,n)
  return labels,np.array([np.diag(b,k=-k).sum() for k in labels])
 def poisson(mu,n=44):
  arr=[math.exp(-mu)]
  for k in range(1,n):arr.append(arr[-1]*mu/k)
  return np.array(arr)
 up=poisson(eta**2*(temp+1));dn=poisson(eta**2*temp)
 n=len(up)
 return np.arange(-n+1,n),np.convolve(up,dn[::-1])
def run(eid,r,raw=False,rival=False,depth=4096):
 eta,t,delta,ph,temp=[r[k] for k in ('eta','time','delta','phase','thermal')]
 w=.32 if eid=='G563' else .55
 if eid in ('G563','T502','T501'):temp=0.
 labels,p=sidebands(eta,temp,raw,depth)
 if eid=='T500':
  z=np.dot(p,np.exp(-1j*labels*t))
  if rival:z=abs(z)
  return [(.5*(1+(np.exp(1j*ph)*z).real),1.)]
 if eid=='G563':
  l=lambda x:w*w/(w*w+(delta-x)**2)
  return [(l(eta**2) if rival else np.dot(p,l(labels)),1.)]
 if eid=='T501':
  ix,q=sidebands(.82*eta,0,raw,depth)
  spectrum=p[:,None]*q[None,:]
  mismatch=delta-labels[:,None]-1.37*ix[None,:]
  accept=w*w/(w*w+mismatch**2)
  clock=(1+np.cos(ph+(1.12+t*.17)*ix))/2
  den=np.sum(spectrum*accept)
  num=(den*np.dot(q,clock)) if rival else np.sum(spectrum*accept*clock[None,:])
  return [(num,den)]
 if eid=='G564':
  red=p[labels==-1].item();blue=p[labels==1].item()
  return [((red+blue)/2 if rival else red,1.),((red+blue)/2 if rival else blue,1.)]
 # Time-bin controller is coherently prepared with density proportional to exp(−γt).
 # The amplitude for each intermediate phonon sector contains D matrix elements
 # for both kicks, giving sideband *probability* weights before the coherent sum.
 gamma=.42;freq=delta-labels
 if raw:
  nodes,ww=np.polynomial.legendre.leggauss(36 if depth==1024 else 96)
  times=(nodes+1)*t/2
  weight=ww*t/2*np.exp(-gamma*times)*gamma/(-math.expm1(-gamma*t))
  path=np.exp(1j*freq[:,None]*times[None,:])@weight
 else:
  a=gamma-1j*freq
  path=(-np.expm1(-a*t))/a *gamma/(-math.expm1(-gamma*t))
 terms=p*path
 prob=float(np.sum(abs(terms)**2)) if rival else abs(np.sum(terms))**2
 return [(prob,1.)]
def reduced(eid,r,rival=False):
 arr=[p/d for p,d in run(eid,r,rival=rival)];return arr[0] if len(arr)==1 else arr[0]-arr[1]
def records(eid,r,fineness=4096):return run(eid,r,True,False,fineness)
