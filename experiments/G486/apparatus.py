"""Two paid recoil contacts on a carrier, a mode-locked packet and a co-moving echo gate."""
from math import sin,cos,pi,sqrt,ceil
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
def cal():return dict(carrier_mass=1,actuator_masses=[3,5],contact_K=[2.8,5.2],force_equals_K_times_compression=True,reference_rates_rad=[.25,.8],ruler_K=2.0,ruler_mass=1,mark_span=3,ray_c=1,ray_lab_gap=1.0,local_reunion_x=0)
def configurations(ID):
 return [dict(a=a,v=v,split=s,width=w,delay=d,gate=g,tfirst=7.0,ap=12) for a,v,s,w,d,g in [
 (.5,0.,.5,24,1,48),(.5,.36,.25,12,1,48),(.5,.36,.75,12,1,48),(.25,.6,.25,24,1,48),(.25,.6,.75,24,1,48),(.125,.6,.25,24,2.1,48),(.125,.6,.75,24,2.1,48),(.125,.6,.5,12,.7,48),(.25,.36,.35,24,.3,48),(.25,.6,.25,24,1,7.1)]]
def trajectory(c,local):
 v=c['v'];x=0.;next_v=v;t=0.;segments=[];ledger=[];m=1.
 def free(duration):
  nonlocal t,x
  time=t;pos=x;speed=next_v
  segments.append((time,time+duration,lambda z:np.array([pos+speed*(z-time),speed,0.])))
  x+=speed*duration;t+=duration
 free(c['tfirst'])
 for j,(mass,K,fraction) in enumerate(zip([3.,5.],[2.8,5.2],[c['split'],1-c['split']])):
  vin=next_v;dv=-2*v*fraction;u=vin+dv*(m+mass)/(2*mass)
  mu=m*mass/(m+mass);om=sqrt(K/mu);duration=pi/om
  p=x;start=t;V=(m*vin+mass*u)/(m+mass);relative=vin-u
  # A separate approach rail injects each finite actuator at the contact event with the registered speed.
  # The actuator subsequently coasts freely. Release is the first decompression to zero overlap.
  if local:
   def rhs(z,s,K=K,M=mass):force=K*(s[0]-s[2]);return [s[1],-force,s[3],force/M,force*s[3]]
   def open_contact(z,s):return s[0]-s[2]
   open_contact.direction=-1;open_contact.terminal=True
   if abs(relative)>1e-12:
    sol=solve_ivp(rhs,(0,2*duration),[p,vin,p,u,0],rtol=2e-11,atol=2e-12,dense_output=True,events=open_contact,max_step=duration/12)
    duration=float(sol.t_events[0][0])
    def evals(z,start=start,sol=sol,K=K):
     y=sol.sol(np.asarray(z)-start);return np.array([y[0],y[1],-K*(y[0]-y[2])])
    end=sol.sol(duration);maxstrain=-(sol.sol(duration/2)[2]-sol.sol(duration/2)[0]);work=float(end[4]);vact=float(end[3]);endx=float(end[0]);endv=float(end[1])
   else:
    def evals(z,p=p):return np.array([np.asarray(z)*0+p,np.asarray(z)*0,np.asarray(z)*0])
    maxstrain=work=vact=endv=0.;endx=p
  else:
   def evals(z,st=start,p=p,V=V,rel=relative,M=mass,om=om):
    s=np.asarray(z)-st;C=M/(1+M)*rel
    return np.array([p+V*s+C*np.sin(om*s)/om,V+C*np.cos(om*s),-C*om*np.sin(om*s)])
   endx=p+V*duration;endv=2*V-vin;vact=2*V-u;work=.5*mass*(vact*vact-u*u);maxstrain=relative/om
  ledger.append(dict(initial_actuator_speed=u,final_actuator_speed=vact,impulse=mass*(vact-u),actuator_work=work,peak_compression=float(maxstrain),contact_start=start,contact_end=t+duration,contact_X=p,carrier_in=vin,carrier_out=endv,initial_KE=.5*mass*u*u,final_KE=.5*mass*vact*vact))
  segments.append((t,t+duration,evals));t+=duration;x=endx;next_v=endv
  if j==0:free(c['delay'])
 # Home pad accepts the first inward zero crossing after both releases; initial stationary calibration
 # is read after the same outbound coast, two no-load contact timers and return coast.
 if abs(v)<1e-12:free(c['tfirst'])
 else:
  if x<=0 or next_v>=0:raise RuntimeError('unsupported trajectory: no inward home crossing')
  dur=brentq(lambda z:x+next_v*z,0,100) if local else -x/next_v
  free(dur)
 def state(z):
  for start,end,read in segments:
   if z<=end+1e-10:return read(z)
  return segments[-1][2](z)
 return t,segments,ledger,state

def clock(c,T,segments,rate,local,ballistic=False):
 a,w=c['a'],c['width'];theta=a*rate
 # Finite Gaussian spectrum in physical units. Uniform positive-band force lock shifts its carrier.
 # The local phase monitor samples the transported overlap frequently enough to unwrap phase.
 p=np.linspace(-4/w,4/w,121);q=a*p;weights=np.exp(-2*(w*p)**2);weights/=weights.sum()
 shape=np.zeros_like(p);phasors=[1+0j];steps=0
 def integrand(v):
  k=np.arcsin(np.tan(theta)*v/np.sqrt(1-v*v))
  return (np.arccos(np.clip(np.cos(theta)*np.cos(k+q),-1,1))-v*(k+q))/a
 nodes,wt=np.polynomial.legendre.leggauss(4 if local else 12)
 # Independent local end states vs analytic two-mass normal mode, and 4-node vs 12-node per panel.
 for start,end,read in segments:
  panels=max(1,ceil((end-start)/(.35 if local else .9)))
  for l,h in zip(np.linspace(start,end,panels+1)[:-1],np.linspace(start,end,panels+1)[1:]):
   mid=(h+l)/2;half=(h-l)/2;inc=np.zeros_like(p)
   for node,weight in zip(nodes,wt):
    vel=((c['v'] if mid+half*node<T/2 else -c['v']) if ballistic else float(read(mid+half*node)[1]));inc+=weight*integrand(vel)
   shape+=half*inc;phasors.append(np.sum(weights*np.exp(-1j*shape)));steps+=1
 z=np.asarray(phasors);ang=-np.unwrap(np.angle(z))[-1]
 rest_phase=(np.arccos(np.cos(theta)*np.cos(q))/a)
 rest_series=[np.sum(weights*np.exp(-1j*rest_phase*t)) for t in np.linspace(0,T,steps+1)]
 rest=-np.unwrap(np.angle(rest_series))[-1]
 return float(ang/rest),float(min(abs(z)))
def optical(T,state,local):
 gap=1.;t=x=0.;direction=1;returns=[]
 while t<T-1e-10:
  target=lambda z:float(state(z)[0])+(gap if direction>0 else 0)
  error=lambda z:direction*(x+direction*(z-t)-target(z))
  if error(T)<-1e-10:break
  if local:
   # ordered bisection of sign change; candidate independently uses safeguarded inverse interpolation.
   lo,hi=t,T
   for _ in range(48):
    mid=(lo+hi)/2
    if error(mid)>0:hi=mid
    else:lo=mid
   hit=(lo+hi)/2
  else:hit=brentq(error,t,T,xtol=2e-13)
  x=target(hit);t=hit
  if direction<0:returns.append(t)
  direction=-direction
 return returns
def reading(ID,c,local):
 T,seg,rec,state=trajectory(c,local); gate=T<=c['gate'];v=c['v']
 trace=dict(local_return=bool(gate),home_mark=float(state(T)[0]),rendezvous=T,gate=c['gate'],actuators=rec,total_actuator_impulse=sum(r['impulse'] for r in rec),net_actuator_work=sum(r['actuator_work'] for r in rec))
 if ID=='T423':
  vals=[clock(c,T,seg,r,local) for r in (.25,.8)];alt=[clock(c,T,seg,r,False,True)[0] for r in (.25,.8)]
  returns=optical(T,state,local);trace.update(A=vals[0][0],B=vals[1][0],min_visibility=min(z[1] for z in vals),coherent=min(z[1] for z in vals)>.08,optical_last=returns[-1],optical_returns=len(returns))
  return vals[1][0]-vals[0][0],alt[1]-alt[0],trace
 if ID=='T424':
  ts=optical(T,state,local)
  # Piecewise inertial comparator uses the same v, T, start and end but removes both compliant encounters.
  home=lambda t:np.array([v*min(t,T-t),0.,0.])
  ref=optical(T,home,False)
  trace.update(returns=ts,ideal_returns=ref)
  return T-ts[-1], T-ref[-1],trace
 if ID=='G485':
  return sum(max(0,z['actuator_work']) for z in rec),0.,trace
 if ID=='G486':
  # Static launch calibration: same compliance but the rival allocates half of the net momentum to contact 1.
  alt=(v*(1+3)/(2*3))/sqrt(2.8/(3/4))
  return rec[0]['peak_compression'],alt,trace
 # Independent material strain of a spring mass driven transversely by measured carrier acceleration.
 K=2.;om=sqrt(K)
 if local:
  z=np.zeros(2)
  for l,h,read in seg:
   s=solve_ivp(lambda t,y:[y[1],-K*y[0]-float(read(t)[2])],(l,h),z,rtol=2e-10,atol=1e-12)
   z=s.y[:,-1]
  dis=float(z[0])
 else:dis=sum(quad(lambda t:-float(read(t)[2])*sin(om*(T-t))/om,l,h,epsabs=2e-11)[0] for l,h,read in seg)
 trace.update(span=3+dis)
 return 3+dis,3.,trace
