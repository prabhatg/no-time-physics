import math,cmath
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad,solve_ivp
def cal():return dict(donor_ground_mass=1.4,receiver_initial_invariant_mass=1.75,rho_A=.7,rho_B=.9,heat_shift_B=.85,hazard=.61,marked_bar_K=2.4,marked_bar_mu=.8,ruler_rest=2.1,c=1,G=1,Msource=1)
def configs(ID):
 return [dict(label=n,re=e,rr=r,delta=de,v=u,sg=s,dwell=T,spread=w,gate=gate,seed=180000+int(ID[1:])*37+i) for i,(n,e,r,de,u,s,T,w,gate) in enumerate([
 ('unloaded',12,12,0.,0.,1,2.3,.3,50),('outward',6,12,.44,.12,1,2.8,.25,50),('reverse launch',12,6,.44,-.12,-1,2.8,.25,50),('hard pump',6,12,.97,.36,1,3.1,.19,50),('inbound',12,6,.84,.31,-1,2.7,.22,50),('short exposure',6,12,.68,-.21,1,1.1,.4,50),('broad meter',6,12,.97,.36,1,3.1,1.4,50),('early closure',6,12,.97,.36,1,3.1,.19,.1)])]
def measure(ID,c,local):
 m=1.75;m0=1.4;dm=c['delta'];M=m0+dm;sg=c['sg'];v0=c['v'];T=c['dwell'];ae=math.sqrt(1-2/c['re']);ar=math.sqrt(1-2/c['rr']);g0=1/math.sqrt(1-v0*v0)
 if local and dm:
  k=brentq(lambda k:k+math.hypot(k,m0)-M,0,dm+1)
 else:k=(M*M-m0*m0)/(2*M)
 E=k*ae/ar;p0=m*g0*v0;energy0=m*g0
 def collect(sign):
  if local:
   en=energy0+E;mom=p0+sign*E;mass=math.sqrt((en-mom)*(en+mom));u=mom/en
  else:
   incident=g0*E*(1-sign*v0);mass=math.sqrt(m*m+2*m*incident)
   speed=sign*incident/(m+incident);u=(speed+v0)/(1+speed*v0)
  return mass-m,u
 Q,v=collect(sg);trace=dict(donor_rest_debit=dm,emitted=k,donor_recoil_kinetic=math.hypot(m0,k)-m0,photon_killing_energy=ae*k,receiver_photon_energy=E,absorber_invariant_heat=Q,absorber_final_speed=v,receiver_energy_after=energy0+E,receiver_p_after=p0+sg*E,rendezvous=T)
 if ID=='T475':
  rate=.61*(1+.18*Q);gate=T*math.sqrt(1-v*v);gate0=T*math.sqrt(1-v0*v0)
  def phase(omega,delta):
   p=-math.expm1(-rate*delta)
   if local:return quad(lambda t:rate*math.exp(-rate*t)*math.sin(omega*t),0,delta)[0]/p
   return (rate*(1-cmath.exp((-rate+1j*omega)*delta))/(rate-1j*omega)).imag/p
  def score(q,proper):return (phase(.9+.85*q,proper)-phase(.7,proper))/2
  aa=phase(.7,gate);bb=phase(.9+.85*Q,gate)
  trace.update(p_gate=-math.expm1(-rate*gate),phase_A=aa,phase_B=bb,proper_gate=gate)
  return (bb-aa)/2,score(E,gate0),trace
 if ID=='T476':
  def state(sign):
   q,vel=collect(sign);tau=T*math.sqrt(1-vel*vel);ang=(.9+.85*q)*tau
   if local:
    sol=solve_ivp(lambda t,z:1j*(.9+.85*q)*math.sqrt(1-vel**2)*z,(0,T),[1+0j],rtol=1e-11,atol=1e-12);rad=np.angle(sol.y[0,-1]);ang+=np.angle(np.exp(1j*(rad-ang)))
   return ang,tau,q
  ab=state(sg);ba=state(-sg);trace.update(ordered_phase=ab,reverse_phase=ba,common_final_energy=energy0+2*E,common_final_momentum=p0)
  return ab[0]-ba[0],0.,trace
 if ID=='T477':
  # Branches differ by twice the local photon momentum in the recorded mechanical meter.
  w=c['spread'];phase=.6+.5*Q
  if local:
   norm=(2*math.pi*w*w)**(-.25)
   fun=lambda p,q:norm*math.exp(-(p-q)**2/(4*w*w))
   lam=quad(lambda p:fun(p,E)*fun(p,-E),-12*w-E,12*w+E,epsabs=1e-12)[0]
   # Basis formed by the two normalized sum/difference meter states.
   a=np.array([math.sqrt((1+min(lam,1))/2),math.sqrt(max(0,1-lam)/2)])
   b=np.array([a[0],-a[1]]);psi=np.vstack([a,np.exp(1j*phase)*b])/math.sqrt(2)
   marginal=2*np.vdot(psi[0],psi[1]).real;sel=psi[:,0];pr=float(np.vdot(sel,sel).real)
   erased=2*(sel[0].conjugate()*sel[1]).real/pr
  else:
   lam=math.exp(-E*E/(2*w*w));pr=(1+lam)/2;marginal=lam*math.cos(phase);erased=math.cos(phase)
  trace.update(p_gate=pr,mechanical_overlap=lam,unselected_X=marginal,selected_X=float(erased))
  # The observation corresponds to randomly assigning opposite signed analyzers to the two equally weighted arms.
  return float((erased-marginal)/2),0.,trace
 if ID=='G538':
  # Heat is weighed in the recoiling absorber rest frame, independently of incident photon energy.
  trace.update(rest_frame_incident=g0*E*(1-sg*v0))
  return Q,g0*E*(1-sg*v0),trace
 w=math.sqrt(2.4/.8);mbar=.8;t1=T*.32;t2=T*.78
 # The two local pressure pickups act with opposite signs at different events. The bar is a transverse device.
 J=sg*E
 if local:
  z=np.zeros(2);s=0.
  for t,j in [(t1,J),(t2,-J),(T,0)]:
   sol=solve_ivp(lambda h,y:[y[1],-w*w*y[0]],(s,t),z,rtol=2e-11,atol=1e-12);z=sol.y[:,-1];z[1]+=j/mbar;s=t
  dx=z[0]
 else:dx=J/(mbar*w)*(math.sin(w*(T-t1))-math.sin(w*(T-t2)))
 trace.update(first_pickup=J,second_pickup=-J,loaded_tip=2.1+dx,marks_on_reference_slice=True)
 return float(2.1+dx),2.1,trace
def protocol(ID):
 return {'T475':'A finite donor initially at rest radiates into a radial null mode. Its final unexcited mass, recoil and Killing energy fix the photon seen at the receiving laboratory. A moving finite absorber takes both energy and momentum. Its invariant heat shifts species B and leaves species A unchanged. A first decay stops both probes before a locally signaled finite gate. The primary signed comparator is half their sine-quadrature difference, accessible by randomized equal-probability species assignment with reversed sign on the A analyzer.','T476':'Deliver two equal counterpropagating photon energies separated by a fixed finite laboratory interval. Exchange their order between matched carriers. The total final laboratory four-momentum is identical. Compare accumulated intermediate phase using a coarse winding counter plus a complex analyzer. A pulse arriving at the end leaves no remaining free-precession interval.','T477':'A single recoiling preparation produces two tagged amplitudes with displaced Gaussian mechanical momenta. Coherently project the meter on their even sum, then compare the X analyzer with an unselected reference. Report half their normalized difference. The corrected instrument compares equally weighted ensembles: the unselected reference receives an independent random thinning matched to eraser-port acceptance. The trace and ledger distinguish rejection from loss.','G538':'A calorimetric rest-mass tag at the receiver separately weighs invariant heat gained after a single absorbed redshifted photon. The calorimeter and the initial Doppler record give a competing photon-energy-only prescription. Check the full local and Killing energy ledgers.','G539':'At two separately scheduled local contacts route opposite photon momenta into a transverse spring gauge. Mark the physical location of its tip at a common terminal gate. The unloaded origin mark is calibrated on a separate material sample; no echo time is used as length.'}[ID]
