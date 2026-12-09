import math
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
def cal():return dict(outer_r=12,M=1,c=1,G=1,R=.22,omega=.19,rod_K=2.7,rod_m=.9,rod_rest=1.4,clock_phase_interval=2.8,sensor_commissioning_sigma=1.0)
def configs(ID):
 return [dict(label=n,base=r,A=A,D=d,window=win,mass=m,tilt=p,gate=g,seed=179000+int(ID[1:])*31+i) for i,(n,r,A,d,win,m,p,g) in enumerate([
 ('coincident',12.,0.,40.,9,.15,0,70),('inward',10.,-2.1,35.,10,.16,0,70),('outward',7.2,2.3,33.,12,.24,0,70),('short gate',8.3,-2.5,29.,6.4,.18,.8,70),('deep transfer',9.4,-3.6,33.,12,.25,1.57,70),('reverse tide',7.7,2.6,36.,11,.36,1.57,70),('heavier donor',9.4,-3.6,33.,12,.65,.3,70),('lost courier',9.4,-3.6,33.,12,.25,.3,1)])]
def measure(ID,c,local):
 m=1.;ref=math.sqrt(1-2/12);D=c['D'];base=c['base'];A=c['A'];T=c['window']
 f=lambda r:1-2/r
 r=lambda t:base+A*math.sin(math.pi*t/D)**2
 dr=lambda t:A*math.pi/D*math.sin(2*math.pi*t/D)
 fac=lambda t:math.sqrt(f(r(t))/ref**2-dr(t)**2/f(r(t)))
 lens=lambda rr:rr+2*math.log(rr/2-1)
 def travel(rr):return ref*(quad(lambda h:1/f(h),rr,12,epsabs=1e-12)[0] if local else lens(12)-lens(rr))
 def U(t):
  if not local:return quad(fac,0,t,epsabs=1e-12)[0]
  return solve_ivp(lambda h,s:[fac(h)],(0,t),[0],rtol=2e-11,atol=2e-13).y[0,-1] if t else 0.
 trace=dict(path_start=r(0),path_end=r(D),outer_radius=12.,proper_exposure=U(D),travel_initial=travel(base),registered_gate=c['gate'])
 if ID=='T473':
  # Public arrival deadline includes initial light travel to allow an exchange even on the deep paths.
  deadline=T+travel(base)
  stop=brentq(lambda t:t+travel(r(t))-deadline,0,D)
  te=U(stop);R=.22;om=.19
  def ca(ex):return (R*(-np.expm1((-R+1j*om)*ex))/(R-1j*om)).real/(-np.expm1(-R*ex))
  if local: # Evolve survival and the stopped analyzer moment in coordinate time.
   def rhs(t,w):u,p,m=w;g=fac(t);return [g,-R*p*g,R*p*g*math.cos(om*u)]
   sol=solve_ivp(rhs,(0,stop),[0,1,0],rtol=2e-11,atol=2e-12);u,s,mom=sol.y[:,-1];val=mom/(1-s)
  else:val=ca(te)
  trace.update(stop_time=stop,clock_at_stop=te,p_gate=float(-np.expm1(-R*te)),transfer_deadline=deadline)
  return float(val),float(ca(math.sqrt(f(base))/ref*T)),trace
 if ID=='T474':
  t1=brentq(lambda t:U(t)-2.8,0,D);t2=brentq(lambda t:U(t)-5.6,0,D)
  a1=t1+travel(r(t1));a2=t2+travel(r(t2));trace.update(emissions=[t1,t2],arrivals=[a1,a2])
  return 2.8/(a2-a1),math.sqrt(f(base))/ref,trace
 if ID=='G535':
  lo,hi=sorted([r(0),r(D/2)])
  if local:
   # March successive local material marks along the radial slice: dr/dell=sqrt(f).
   if lo==hi:span=0.
   else:
    def hit(t,y):return y[0]-hi
    hit.terminal=True
    sol=solve_ivp(lambda t,y:[math.sqrt(f(y[0]))],(0,20),[lo],events=hit,rtol=1e-11,atol=1e-12);span=sol.t_events[0][0]
  else:span=quad(lambda x:1/math.sqrt(f(x)),lo,hi)[0]
  trace.update(mark_spacing=.1,whole_marks=int(span/.1),last_partial_mark=span/.1-int(span/.1))
  return span,hi-lo,trace
 if ID=='G536':
  start,stop=r(0),r(D/2);mass=c['mass']
  if local:
   # Killing-referenced work: local support force times proper marked distance times lapse-to-outer.
   val=quad(lambda x:mass/(x*x*math.sqrt(f(x)))*(1/math.sqrt(f(x)))*math.sqrt(f(x))/ref,start,stop)[0]
  else:val=mass*(math.sqrt(f(stop))-math.sqrt(f(start)))/ref
  trace.update(body_mass=mass,r_out=stop,endpoint_KE=0.)
  return val,mass*(1/start-1/stop)/ref,trace
 # Transported small, anisotropic strain gauge subtracts its static-at-launch tide.
 L,K,mu=1.4,2.7,.9
 sensor=lambda t:(3*math.cos(c['tilt'])**2-1)*(1/r(t)**3-1/base**3)
 if local:
  def rhs(t,z):g=fac(t);return [g*z[1],g*(-K/mu*z[0]+L*sensor(t))]
  sol=solve_ivp(rhs,(0,D),[0,0],rtol=2e-11,atol=1e-13);ext=sol.y[0,-1]
 else:
  omega=math.sqrt(K/mu);final=U(D)
  ext=quad(lambda t:fac(t)*L*sensor(t)*math.sin(omega*(final-U(t)))/omega,0,D,epsabs=2e-13,limit=100)[0]
 trace.update(mark_span=L+ext,orientation=c['tilt'])
 return L+ext,L,trace
def protocol(ID):
 return {'T473':'The local mobile qubit oscillates against its own Poisson exchange hazard and reports signed X at the first exchange before a remote return deadline. The static detector time equals emission time plus the outward null travel interval. Integrating cos(Ωτ) against the truncated proper-time hazard and independently evolving the survival/moment ODE predict the signed count.','T474':'A moving emitter sends its first two rays when integrated rest-calibrated local phase reaches 2.8 and 5.6 time units. Trace those emissions to the outer station, which counts their interval. No external simultaneous phase measurement of the moving oscillator is used.','G535':'At launch and maximum excursion a set of material stations measures proper radial interval by contiguous locally calibrated marks on the static slice. A radial lapse quadrature is independently checked by evolving the end of a material chain at dr/dell=sqrt(f). Record whole marks plus a fractional final tip.','G536':'Support work is accumulated while moving a payload of specified invariant mass between the two endpoint radii with rest at both ends. A reference work store uses the local force, proper radial displacement and locally exchanged redshift. Stop at the first turning point before driving the payload home.','G537':'An initially compensated, oriented two-mark spring gauge oscillates while the carrier makes its closed excursion. The detector reads its actual endpoint span at reunion. Compare a retarded oscillator Green function in proper time against direct evolution of the two phase-space coordinates.'}[ID]
