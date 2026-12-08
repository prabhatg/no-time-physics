"""Held thin-shell simulator in a common outgoing null chart; proper time is matched on the shelf."""
from common import *
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from ledger import register
class Device:
 def __init__(self,s,kind,on):
  self.s=s;self.kind=kind;self.m=s['m'];self.D=s['D'];self.c=s['s'];self.b=s['b'];self.k=.00572 if on else 0.;self.alpha=.50
  def loss(s,q):
   if not self.k:return 0.
   return s['m']-solve_ivp(lambda e,y:[-math.sqrt(f(y[0],s['a']))],(0,self.k*q),[s['m']],rtol=2e-12,atol=1e-14).y[0,-1]
  self.amount=loss(s,s['q'])
  # Reconstruct the commanded normalized mass release independently from the near short-clock rates.
  delta=loss(SHORT,4);initial=SHORT['m'];G=np.linspace(0.,1,129);v=[]
  if delta:
   d0=diff(initial);d1=diff(initial-delta)
   for h in G:
    mm=brentq(lambda m:diff(m)-d0-(d1-d0)*h,initial-delta-1e-9,initial+1e-9)
    v.append((initial-mm)/delta)
  else:v=G
  self.fit=CubicSpline(G,v)
 def fields(self,u):
  s=self.s;t=u/self.D
  if t<=0:H=0.
  elif t>=1:H=1.
  else:
   weights=[2,28,16,4,4,16,28,2];i=int(8*t);x=8*t-i
   q=x+(0.9*math.sin(2*math.pi*x)/(2*math.pi) if self.kind=='alias' else 0.)
   H=(sum(weights[:i])+weights[i]*q)/100
  removed=self.amount*float(self.fit(H));i=self.m-removed;o=self.m-(1-self.alpha)*removed
  return i,o,math.sqrt((1-2*i/self.c)/(1-2*o/self.c))
 def local(self,r,u):
  i,o,A=self.fields(u);return math.sqrt(1-2*(i if r<self.c else o)/r)*(1 if r<self.c else A)
 def inte(self,fn,l,h):
  return quad(fn,l,h,points=[self.D*j/8 for j in range(9) if l<self.D*j/8<h],epsabs=1e-10,limit=100)[0]
 def carrier(self,u0,v):
  s=self.s;b=s['b'];h=s['planes'][0];m=s['m'];guide=.57
  pre=quad(lambda r:math.sqrt(1-guide*guide)/(guide*math.sqrt(1-2*m/r)),h,b)[0]+.055
  P=-(1+v)/math.sqrt((1-v*v)*f(m,b))
  def rhs(u,y):
   r,P,t,x,p,xx,pp=y;i,o,A=self.fields(u);dt=-A/P
   return [A*(1/P**2-f(o,r))/2,A*o*P/r**2,dt,2*dt*p,-2*dt*x,-4.7*dt*pp,4.7*dt*xx]
  def surf(r0):
   def hit(u,y):return y[0]-r0
   hit.direction=-1;hit.terminal=(r0==s['planes'][1]);return hit
  sol=solve_ivp(rhs,(u0,u0+15),[b,P,pre,math.cos(2*pre),-math.sin(2*pre),math.cos(4.7*pre),math.sin(4.7*pre)],events=[surf(r) for r in s['planes']],rtol=2e-10,atol=4e-12,method='DOP853',max_step=.055)
  out=[]
  for ts,ys in zip(sol.t_events,sol.y_events):
   if len(ts)!=1:raise ValueError('carrier missed physical detector crossing')
   u=ts[0];r,P,t,x,p,xx,pp=ys[0];i,o,A=self.fields(u);Z=-math.sqrt(f(o,r))*P
   gamma=(Z+1/Z)/2;speed=math.sqrt(1-1/gamma**2)
   out.append((u,t,speed,self.inte(lambda z:self.local(r,z),-1.6,u),complex(x,-p),complex(xx,pp)))
  return out
 def physical(self,typ):
  s=self.s;b=self.b;c=self.c;D=self.D;m=self.m;out={}
  if typ=='G226':
   def steady(r,end):
    i,o,A=self.fields(2*D if end else -1)
    def segment(l,h,mm,norm):
     def hit(x,y):return y[0]-h
     hit.terminal=True
     # Proper rod steps and one-way optical coordinate duration on the same endpoints.
     z=solve_ivp(lambda L,y:[math.sqrt(f(mm,y[0])),1/(norm*math.sqrt(f(mm,y[0])))],(0,8),[l,0],events=hit,rtol=2e-12,atol=1e-14,max_step=.03)
     return np.array([z.t_events[0][0],z.y_events[0][0,1]])
    u=segment(max(c,r),b,o,A)
    if r<c:u+=segment(r,c,i,1.)
    u[1]*=2*A*N(o,b);return u
   for tag,r in zip(('across','outside'),s['arms']):
    before=steady(r,False);after=steady(r,True)
    for label,j,res in [('rod',0,1e-6),('radar',1,1e-7)]:
     out[tag+'/'+label]=(round(after[j]/res)-round(before[j]/res))*res
  elif typ=='G227':
   for tag,r in [('inner',s['arms'][0]),('between',s['arms'][1]),('external',b+.8)]:
    for t in (.15625,.21875,.50,.78125,1.):
     i,o,A=self.fields(D*t);mm=(i if r<c else o) if r<b else s['M'];prev=m if r<b else s['M']
     out[f'{tag}/curvature/{t}']=((1-f(mm,r))-(1-f(prev,r)))/r**2
   i,o,A=self.fields(2*D)
   # Integrate incident and transmitted null energy in local receiver frames using mass as parameter.
   E=lambda l,r,x:quad(lambda w:1/math.sqrt(1-2*w/x),l,r)[0]
   e=E(i,m,s['a']);shelf=E(i,m,c)-E(o,m,c);ext=E(o,m,b)
   outer0=b*(N(m,b)-N(s['M'],b));final=b/2*(1-(N(o,b)-(outer0+ext)/b)**2)
   out.update(emitted_proper=e,shelf_proper=shelf,outer_proper=ext,outer_bond=.75*ext,outer_heat=.25*ext,inner_mass_flux=m-i,transmitted_mass_flux=m-o,exterior_mass_change=final-s['M'],support_area_work=0.)
  elif typ=='T164':
   l,h=s['arms'];base=N(m,h)-N(m,l)
   for tag,w in [('A',140.),('B',195.)]:
    for label,x,y in [('ramsey',0,D),('within_cell',.125*D,.1875*D),('echo',0,D)]:
     def rhs(u,z,sgn):
      om=sgn*w*(self.local(h,u)-self.local(l,u)-base)
      return [-om*z[1],om*z[0],om]
     z=[1.,0.,0.]
     segments=[(x,.5*D,1.),(.5*D,y,-1.)] if label=='echo' else [(x,y,1.)]
     for L,R,sgn in segments:
      z=solve_ivp(lambda u,v:rhs(u,v,sgn),(L,R),z,method='DOP853',rtol=1e-11,atol=2e-13,max_step=D/90).y[:,-1]
     out[tag+'/'+label+'/phase']=z[2];out[tag+'/'+label+'/coherence']=complex(z[0],z[1])
  return out

def main():
 typ=Path('experiment.txt').read_text().strip();obs=[];paths=[];ledgers=[];checks=[]
 for name,s in CASES.items():
  for world in ('spread','alias','zero'):
   d=Device(s,world,world!='zero')
   if typ in ('T162','T163'):
    tr=[d.carrier(u,v) for u in (-.95,-.25) for v in (.40,.59,.76)]
    result,raw,books=register(tr,typ,'fitted')
    for r in raw:paths.append(dict(layout=name,world=world,**r))
    for r in books:
     ledgers.append(dict(layout=name,world=world,**r))
     closure=max(abs(r['no_capture']+r['captures']-1),abs(r['store_spent']-r['prepare_heat']-r['sense_heat']-r['trigger_heat']-r['reset_heat']))
     checks.append(dict(layout=name,world=world,test=r['material']+'/closure',residual=closure,bound=1e-10))
   else:
    result=d.physical(typ)
    if world=='zero':
     res=max(abs(z-1) if key.endswith('/coherence') else abs(z) for key,z in result.items())
     checks.append(dict(layout=name,world=world,test='zero_control',residual=res,bound=2e-8))
   i,o,A=d.fields(s['D']*.217);checks.append(dict(layout=name,world=world,test='shelf_proper_time_matching',residual=abs(N(i,s['s'])-A*N(o,s['s'])),bound=1e-12))
   for key,z in result.items():
    z=complex(z);obs.append(dict(layout=name,world=world,obs=key,real=z.real,imag=z.imag))
 write('instrument.csv',obs);write('checks.csv',[dict(r,passed=int(r['residual']<r['bound'])) for r in checks])
 if paths:write('branches.csv',paths);write('detector.csv',ledgers)
if __name__=='__main__':main()
