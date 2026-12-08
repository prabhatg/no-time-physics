"""Independent held apparatus. Massive carrier uses covariant momentum in retarded time."""
from common import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
# Generating coupling is kept outside the isolated forecaster.
TRUE_K=.00572
class Apparatus:
 def __init__(self,s,k,model='matched'):
  self.s=s;self.m0=s['m'];self.b=s['b'];self.D=s['D'];self.model=model
  e=k*s['q']
  self.end=(solve_ivp(lambda w,y:[-math.sqrt(f(y[0],s['a']))],(0,e),[self.m0],rtol=1e-12,atol=1e-14).y[0,-1] if e else self.m0)
  self.dm=self.m0-self.end
 def norm(self,u):
  def pulse(v):
   if v<=0 or v>=1:return 0.
   return 6*v*(1-v)
  if self.model=='delayed':return pulse((u/self.D-.48)/.52)/(.52*self.D)
  p,q=self.s['packets']
  return (p*pulse(u/self.D/.36)/.36+q*pulse((u/self.D-.55)/.45)/.45)/self.D
 def prepare(self):
  self.mgrid=solve_ivp(lambda u,y:[-self.dm*self.norm(u)],(0,self.D),[self.m0],dense_output=True,rtol=1e-12,atol=1e-14,max_step=.016).sol
 def m(self,u):
  return self.m0 if u<=0 else (self.end if u>=self.D else self.mgrid(u)[0])
 def metric_time(self,r,lo,hi):
  return quad(lambda u:math.sqrt(1-2*self.m(u)/r),lo,hi,epsabs=3e-11,limit=70)[0]
 def carrier(self,u0,v):
  s=self.s;b=self.b;home=s['planes'][0];g=.56;m=s['m']
  # Outbound guide moves at fixed local speed g in a static pre-release geometry.
  def outbound(r,y):
   F=1-2*m/r
   return [(1/g-1)/F,math.sqrt(1-g*g)/(g*math.sqrt(F))]
  leg=solve_ivp(outbound,(home,b),[0.,0.],rtol=1e-11,atol=1e-13)
  u_depart=u0-.08/math.sqrt(f(m,b))-leg.y[0,-1];prior=.08+leg.y[1,-1]
  # p_r=-du/dtau. Hamiltonian H=-p_u p_r+f p_r²/2=-1/2, dr/du=(1/p_r²−f)/2.
  P=-(1+v)/math.sqrt((1-v*v)*f(m,b));theta=1.8*prior;phi=4.4*prior
  def rhs(u,z):
   r,P,t,q,p,c,ss=z;m=self.m(u);a=-1/P
   return [(1/P**2-(1-2*m/r))/2,m*P/r**2,a,1.8*a*p,-1.8*a*q,-4.4*a*ss,4.4*a*c]
  def surface(r0):
   def cross(u,z):return z[0]-r0
   cross.direction=-1;cross.terminal=(r0==s['planes'][1]);return cross
  sol=solve_ivp(rhs,(u0,u0+15),[b,P,prior,math.cos(theta),-math.sin(theta),math.cos(phi),math.sin(phi)],method='DOP853',rtol=3e-11,atol=1e-12,events=[surface(r) for r in s['planes']],max_step=.08)
  out=[]
  for ts,zs in zip(sol.t_events,sol.y_events):
   if len(ts)!=1:raise ValueError('missing return crossing')
   u=ts[0];r,P,t,q,p,c,ss=zs[0];N=math.sqrt(1-2*self.m(u)/r)
   gamma=-(N*P+1/(N*P))/2;speed=math.sqrt(1-1/gamma**2)
   out.append((u,t,speed,self.metric_time(r,-2.,u),complex(q,-p),complex(c,ss),u_depart))
  return out
 def rod(self,m,lo,hi):
  def hit(l,r):return r[0]-hi
  hit.terminal=True
  return solve_ivp(lambda l,r:[math.sqrt(f(m,r[0]))],(0,8),[lo],events=hit,rtol=1e-10,atol=2e-12,max_step=.035).t_events[0][0]
 def radar(self,m,lo,hi):
  def hit(u,r):return r[0]-lo
  hit.terminal=True
  z=solve_ivp(lambda u,r:[-f(m,r[0])/2,math.sqrt(f(m,hi))],(0,12),[hi,0.],events=hit,rtol=1e-10,atol=2e-12,max_step=.04)
  return z.y_events[0][0,1]
 def measure(self):
  s=self.s;b=self.b;a=s['a'];m=self.m0;end=self.end
  out={}
  for r in s['planes']:
   for name,fn,pitch in [('rod',self.rod,1e-6),('radar',self.radar,1e-7)]:
    out[f'{name}/{r}']=(round(fn(end,r,b)/pitch)-round(fn(m,r,b)/pitch))*pitch
   for z in (.18,.5,.85):
    u=z*self.D;h=8e-5
    def rat(t):return self.metric_time(r,t-h,t+h)/self.metric_time(b,t-h,t+h)
    out[f'frequency/{r}/{z}']=rat(u)-rat(-1.)
  for label,r in [('annular',s['planes'][0]),('outer',4.)]:
   for v in (.18,.5,.85,1.):
    # Intrinsic angular sectional curvature (1−g^rr)/r² is 2m/r³ in spherical symmetry.
    delta=(1-(1-2*self.m(v*self.D)/r))/r**2-(1-(1-2*m/r))/r**2
    out[f'tide/{label}/{v}']=delta if label=='annular' else 0.
  def energy(r):
   return quad(lambda u:self.dm*self.norm(u)/math.sqrt(f(self.m(u),r)),0,self.D,points=[.36*self.D,.55*self.D],epsabs=1e-12)[0]
  dep=energy(b)
  initial=b*(math.sqrt(f(m,b))-math.sqrt(f(s['exterior'],b)));final=initial+dep
  ext=b/2*(1-(math.sqrt(f(end,b))-final/b)**2)
  out.update(emitter_release=energy(a),field_flux=quad(lambda u:self.dm*self.norm(u),0,self.D,points=[.36*self.D,.55*self.D])[0],receiver_heat=.25*dep,receiver_bond=.75*dep,exterior_mass_change=ext-s['exterior'],support_area_work=0.)
  def stress(u):
   inn=self.m(u);dmu=-self.dm*self.norm(u)
   A=lambda mm,mp:(1-mm/b)/(b*math.sqrt(f(mm,b)))-mp/(b*f(mm,b)**1.5)
   return (A(s['exterior'],0)-A(inn,dmu))/(8*math.pi)
  out['support_pressure']=stress(.18*self.D)-stress(-1)
  return out
