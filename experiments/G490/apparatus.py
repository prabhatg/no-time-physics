"""Two independent causal chains of local energy-bearing records; their join has no duration."""
from itertools import combinations
from math import cos,sin,atan2,sqrt
import numpy as np
from scipy.optimize import minimize_scalar
def cal():return dict(threshold_energy=4,rotor_radians_per_energy=.24,spring_K=1,plastic_yield=1.15,qubit_gap=1,marked_rest_span=3,clock_zero_phase=0)
def configurations(ID):
 return [dict(A=a,B=b,amplitude=amp,orientation=orient,material=mat,hot=hot,cold=cold,force=force) for a,b,amp,orient,mat,hot,cold,force in [
 ([2],[2],0,1,1,.5,.5,0),([2,1],[2],.52,1,1,.85,.15,.25),([2,1],[2],.52,-1,1,.85,.15,.25),([2,2],[1,2],.8,1,.7,.85,.15,.42),([2,2],[1,2],.8,1,1.7,.85,.15,.42),([3,1],[1,1],1.2,-1,.8,.72,.12,.3),([3,1,1],[3,2],.65,1,1.6,.88,.4,.31),([2],[1,1],.32,1,1.2,.9,.1,.28),([1,3],[1,1,1],.9,-1,.75,.57,.46,-.14)]]
def schedule(c,priority,local):
 if not local:
  return [(t,i,e) for t in priority for i,e in enumerate(c[t])]
 # Mailboxes contain only a stream's next token; arrival enables that stream's successor.
 # The two local priority policies resolve the race. No event carries a time or waiting duration.
 pending={k:list(enumerate(c[k])) for k in 'AB'};done=[]
 while any(pending.values()):
  candidates=[k for k in priority if pending[k]];s=candidates[0];idx,e=pending[s].pop(0);done.append((s,idx,e))
 return done
def all_orders(c):
 for ix in combinations(range(len(c['A'])+len(c['B'])),len(c['A'])):
  mapping=set(ix);a=b=0;res=[]
  for j in range(len(c['A'])+len(c['B'])):
   if j in mapping:res.append(('A',a,c['A'][a]));a+=1
   else:res.append(('B',b,c['B'][b]));b+=1
  yield res
def reading(ID,c,local):
 ab=schedule(c,'AB',local);ba=schedule(c,'BA',local);tau=.24
 log=dict(A_first=ab,B_first=ba,event_count=len(ab),total_energy=sum(k for _,_,k in ab),contact_order_units='causal precedence only')
 if ID=='T428':
  def instruments(seq):
   tick=res=0;z=1+0j;sumphase=0
   for _,_,e in seq:
    res+=e
    while res>=4:res-=4;tick+=1
    znext=z*complex(cos(tau*e),sin(tau*e));edge=znext*z.conjugate();sumphase+=atan2(edge.imag,edge.real);z=znext
   return tick,res,sumphase/tau
  allowed=list(all_orders(c)); triples=[instruments(s) for s in allowed];tick,res,rotor=triples[0];energy=sum(c['A'])+sum(c['B'])
  log.update(legal_orders=len(allowed),ticks=tick,residue=res,rotor_energy=rotor,largest_full_disagreement=max(abs(z-(4*t+r)) for t,r,z in triples))
  return (rotor-4*tick if local else energy%4),0.,log
 if ID=='T429':
  def zaxis(seq):
   if local:
    psi=np.array([1,1],complex)/sqrt(2)
    for src,idx,e in seq:
     angle=c['amplitude']*e*(1 if src=='A' else c['orientation'])
     P=np.array([[0,1],[1,0]]) if src=='A' else np.diag([1,-1])
     psi=(cos(angle/2)*np.eye(2)-1j*sin(angle/2)*P)@psi
    return abs(psi[0])**2-abs(psi[1])**2
   v=np.array([1.,0,0])
   for src,idx,e in seq:
    theta=c['amplitude']*e*(1 if src=='A' else c['orientation']);x,y,z=v
    if src=='A':v=np.array([x,cos(theta)*y-sin(theta)*z,sin(theta)*y+cos(theta)*z])
    else:v=np.array([cos(theta)*x-sin(theta)*y,sin(theta)*x+cos(theta)*y,z])
   return v[2]
  ZA,ZB=zaxis(ab),zaxis(ba);vals=[zaxis(s) for s in all_orders(c)];log.update(A_read=float(ZA),B_read=float(ZB),admissible_min=float(min(vals)),admissible_max=float(max(vals)))
  return float(ZA-ZB),0.,log
 if ID=='G490':
  def mark(seq):
   p=x=0.;Y=1.15;hist=[]
   for src,_,e in seq:
    x+=c['amplitude']*(1 if src=='A' else -1)*e
    if not local:p=max(x-Y,min(p,x+Y))
    else:
     # Minimize stored strain plus dissipated slip. The old-state kink is an explicit candidate.
     before=p
     energy=lambda r:.5*(x-r)**2+Y*abs(r-before)
     sol=minimize_scalar(energy,method='bounded',bounds=(min(x,before)-Y,max(x,before)+Y),options={'xatol':1e-12})
     p=min([before,float(sol.x)],key=energy)
    hist.append((x,p))
   return 3+p,hist
  A,ma=mark(ab);B,mb=mark(ba)
  log.update(A_marks=ma,B_marks=mb,free_span_A=A,free_span_B=B)
  return A-B,0.,log
 if ID=='G491':
  # Four serial links with equally numbered labels throughout. Occupied stream marks locally set their spring states.
  m=c['material'];K=np.array([1.6*m,2.2,1.8*m,2.4]);F=c['force'];n=len(K)
  if local:
   M=np.zeros((n,n))
   for j,k in enumerate(K):
    M[j,j]+=k
    if j:
     M[j-1,j-1]+=k;M[j-1,j]-=k;M[j,j-1]-=k
   dl=np.linalg.solve(M,[0,0,0,F]);length=3+dl[-1]
  else:length=3+F*sum(1/K)
  log.update(link_stiffness=K.tolist(),force=F,number_marks=5,unloaded=3)
  return float(length),3+F*sum(1/np.array([1.6,2.2,1.8,2.4])),log
 def heat(seq):
  pop=.5;Q=0;steps=[]
  for src,_,e in seq:
   q=c['hot'] if src=='A' else c['cold'];th=.31*e
   if not local:new=pop+sin(th)**2*(q-pop);bout=q+pop-new
   else:
    U=np.eye(4,dtype=complex);U[1:3,1:3]=[[cos(th),-1j*sin(th)],[-1j*sin(th),cos(th)]]
    rho=U@np.kron(np.diag([1-pop,pop]),np.diag([1-q,q]))@U.conj().T
    diag=rho.diagonal().real;new=float(diag[2]+diag[3]);bout=float(diag[1]+diag[3])
   if src=='B':Q+=(bout-q)
   steps.append((src,pop,new,bout-q));pop=new
  return Q,steps
 a,la=heat(ab);b,lb=heat(ba);log.update(A_first_heat=la,B_first_heat=lb,cold_heat_A=a,cold_heat_B=b)
 return a-b,0.,log
