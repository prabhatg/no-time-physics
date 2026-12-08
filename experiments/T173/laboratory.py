"""Independent forward-time physical instrument. It exports angles and rod counts, never its solver clock."""
from common import *
from scipy.integrate import solve_ivp
REF=1.31
class ReferenceCounter:
 def __init__(self):
  def carry(t,z):return z[1]
  carry.direction=1
  self.osc=solve_ivp(lambda t,z:[-REF*z[1],REF*z[0]],(0,END/REF+.03),[1.,0.],events=carry,dense_output=True,method='DOP853',rtol=1e-12,atol=1e-14,max_step=.08)
  self.rising=[v for v in self.osc.t_events[0] if v>1e-6]
  if len(self.rising)!=2:raise ValueError('reference counter carry failure')
 def read(self,t):
  turns=sum(v<t for v in self.rising)
  x,y=self.osc.sol(t)
  for j,edge in enumerate(self.rising,1):
   if abs(t-edge)<1e-9:return dict(ref_turns=j,ref_subtick=0)
  sub=round((math.atan2(y,x)%TAU)*4096/TAU)
  return dict(ref_turns=turns+sub//4096,ref_subtick=sub%4096)
def make(s,j,world,key,cal):
 R=s['R'];ev=[];cross=[];term=[];horizon=END/REF;refmeter=ReferenceCounter()
 for p in packets(s,j,world,cal):
  if not p['mobile']:
   term.append(dict(key,packet_id=p['id'],species=p['species'],energy=p['e'],terminal='source_sink'));continue
  x=R-s['dx'];v=p['v']*REF;t=p['start']/REF;walls=[R+s['wall']]
  if p['mode'] in (1,2):walls.append(R-s['back'])
  if p['mode']==2:walls.append(R+s['wall'])
  for n,wall in enumerate(walls,1):
   if t>=horizon-1e-12:break
   def surf(r,end=False):
    def hit(t,y):return y[0]-r
    hit.terminal=end;hit.direction=1 if v>0 else -1;return hit
   surfaces=[surf(R-.025),surf(R),surf(R+.025),surf(wall,True)]
   sol=solve_ivp(lambda t,y:[v],(t,horizon),[x],events=surfaces,rtol=1e-10,atol=1e-12,max_step=.33)
   for side,ts in zip(('inner','radius','outer'),sol.t_events):
    for time in ts:
     q=REF*time;sign=1 if v>0 else -1
     record=keyevent(key,p,n,sign,side,q);record.update(refmeter.read(time));cross.append(record)
     if side=='radius':ev.append((q,p['species'],sign*p['e']))
   if not len(sol.t_events[3]):t=horizon;x=sol.y[0,-1];break
   t=sol.t_events[3][0];x=wall;v=-v
  terminal=('flight_at_horizon' if t>=horizon-1e-10 else ('inside_absorbed' if p['mode']==1 else ('outer_absorbed' if p['mode']==0 else 'escaped')))
  term.append(dict(key,packet_id=p['id'],species=p['species'],energy=p['e'],terminal=terminal))
 # The reference itself is a separate rotating quadrature pair, and its turns have a counter.
 # Window pulses are collision-actuated drive transducer states with specified width in reference angle.
 edges={}
 for q,sp,z in ev:
  F=z*(.86 if sp=='stored' else .49)
  for ph,val in [(q,F),(q+s['drivewidth'],-F)]:
   if ph<END:edges[round(ph,13)]=edges.get(round(ph,13),0)+val
 knots=sorted(set(round(i*TAU/16,13) for i in range(33))|set(edges));w=1.125*REF;M=3./w**2
 state=np.array([0.,(.67+.12*j)*REF,1.,0.,1.,0.,0.,1.,0.,0.,0.])
 gn=0.;parts=[];records=[];returns=[];drive=0.
 radius={}
 for q,sp,z in ev:radius[round(q,13)]=radius.get(round(q,13),0)+z
 # x,v,rotor coordinates,doublet coordinates,drive work,reference cosine/sine,atom displacement/velocity.
 for idx,(a,b) in enumerate(zip(knots,knots[1:])):
  drive+=edges.get(a,0);gn+=radius.get(a,0)
  def rhs(t,Y):
   x,v,c,d,u,z,work,rc,rs,y,vy=Y
   wa=REF*(1.12+.64*x);wb=REF*(2.53+{'A':.51,'B':.78,'C':1.02}[key['material']]*x*x)
   grad=-90*.00571989458117714/s['R']**2*gn
   return [v,drive/M-w*w*x,-wa*d,wa*c,-wb*z,wb*u,drive*v,-REF*rs,REF*rc,vy,REF**2*grad]
  def hit(t,Y):return Y[0]
  hit.direction=-1
  sol=solve_ivp(rhs,(a/REF,b/REF),state,method='DOP853',rtol=1e-11,atol=2e-13,dense_output=True,events=hit,max_step=.065)
  if not sol.success:raise ValueError(sol.message)
  for tt,Y in zip(sol.t_events[0],sol.y_events[0]):
   q=tt*REF
   if q>.05 and (not returns or abs(returns[-1][0]-q)>1e-8):returns.append((q,abs(Y[1]/REF)))
  parts.append((a,b,sol.sol))
  for tag,phi in [('start',a),('mid',(a+b)/2),('end',b)]:
   Y=sol.sol(phi/REF)
   records.append(dict(key,segment=idx,point=tag,**refmeter.read(phi/REF),encoder_count=encoder(Y[0],cal)))
  state=sol.y[:,-1]
 def get(q):
  for a,b,sol in parts:
   if a-1e-10<=q<=b+1e-10:return sol(q/REF)
  raise ValueError(q)
 def clocks(q):
  Y=get(q);return complex(Y[2],Y[3]),complex(Y[4],Y[5])
 def atom(stop):
  y0=get(0.);y1=get(T);y2=get(2*T)
  x1=0. if T>=stop else y1[0];x2=0. if 2*T>=stop else y2[0]
  return y2[9]-2*y1[9]+y0[9]+.85*(x2-2*x1+y0[0])
 return cross,sorted(ev),term,records,returns,clocks,lambda q:get(q)[0],lambda q:get(q)[6],atom,lambda q:refmeter.read(q/REF)

def spatial(s,S,H,cal):
 # Independent force-controlled end points relax to two optical-guide equilibria.
 L=s['L'];K=3.;u=solve_ivp(lambda t,y:[y[1],.16*S-K*(y[0]-.55*L)-2.8*y[1],y[3],.28*H-1.4*K*(y[2]-.45*L)-3.1*y[3]],(0,37),[.55*L,0,.45*L,0.],rtol=1e-11,atol=1e-13).y[:,-1]
 lengths=[u[0],u[2]];n=[1+.035*S,1+.23*H];phase=0
 for l,index in zip(lengths,n):
  def hit(q,r):return r[0]-l
  hit.terminal=True
  t=solve_ivp(lambda q,y:[3.2/index],(0,5),[0],events=hit,rtol=1e-10,atol=1e-12).t_events[0][0]
  phase+=2*t
 return round(sum(lengths)*10000)/10000,round(phase*1e5)/1e5
