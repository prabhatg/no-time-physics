from math import cos,sin,sqrt,pi
import numpy as np
from scipy.integrate import quad,solve_ivp
from trap import trajectory,configurations as base,cal as earlier
def cal():
 c=earlier();c.update(spin_rates=[.25,.8],signed_impulse_gain=[.8,1.45],meter_angle_per_impulse=2.3,marked_trimer_K=[[2,-1,0],[-1,2,-1],[0,-1,2]],circuit_C=1.0,circuit_L=1.7);return c
def configurations(ID):
 cs=base(ID)
 for i,c in enumerate(cs):
  c.update(meter_gain=0 if i==0 else (1.3 if i in (1,2) else 2.3),trigger='release' if i%2 else 'encounter',wiring=-1 if i%3 else 1)
 return cs
AX={'x':np.array([1.,0,0]),'y':np.array([0.,1,0]),'z':np.array([0.,0,1])}
PA={'x':np.array([[0,1],[1,0]],complex),'y':np.array([[0,-1j],[1j,0]]),'z':np.diag([1,-1]).astype(complex)}
def rot(v,a,theta):
 u=AX[a];return cos(theta)*v+sin(theta)*np.cross(u,v)+(1-cos(theta))*np.dot(u,v)*u
def apply(gates,meter,local):
 if local:
  psi=np.kron(np.ones(2)/sqrt(2),[1,0]).astype(complex)
  for a,w in gates:
   if a=='meter':
    B=np.eye(4,dtype=complex);B[2:,2:]=cos(w)*np.eye(2)-1j*sin(w)*PA['x']
   else: B=np.kron(cos(w/2)*np.eye(2)-1j*sin(w/2)*PA[a],np.eye(2))
   psi=B@psi
  return {a:float(np.vdot(psi,np.kron(P,np.eye(2))@psi).real) for a,P in PA.items()}
 v=np.array([1.,0,0])
 for a,w in gates:
  if a=='meter':v=v*np.array([cos(w),cos(w),1])
  else:v=rot(v,a,w)
 return dict(zip(('x','y','z'),v))
def reading(ID,c,local):
 T,seg,rec,state=trajectory(c,local);imp=[r['impulse'] for r in rec]
 contact=[r['contact_end'] for r in rec]
 trace=dict(local_return=T<=c['gate'],mechanics=rec,home=T)
 def tau(l,h):
  total=0
  for s,e,rd in seg:
   left=max(l,s);right=min(h,e)
   if left<right:
    if not local: total+=quad(lambda t:sqrt(1-float(rd(t)[1])**2),left,right)[0]
    else:
     t,w=np.polynomial.legendre.leggauss(18);total+=(right-left)*sum(g*sqrt(1-float(rd((left+right+(right-left)*n)/2)[1])**2) for n,g in zip(t,w))/2
  return total
 def spin(rate,gain,mode,active):
  events=[(contact[0],1,'x',gain*imp[0]),(contact[1],1,'y',gain*imp[1])]
  if mode=='echo' and c['v']!=0:
   loc=contact[0] if c['trigger']=='release' else rec[1]['contact_start']
   events.append((loc if active else T/2,2,'x',pi))
  if mode=='meter' and active:events.append((contact[0],2,'meter',c['meter_gain']*imp[0]))
  if mode=='plain' and not active:events=[]
  gates=[];t=0
  for when,_,ax,angle in sorted(events):
   gates+= [('z',rate*tau(t,when)),(ax,angle)];t=when
  gates.append(('z',rate*tau(t,T)))
  return apply(gates,mode,local)
 if ID=='T425':
  z=[spin(r,g,'plain',True) for r,g in zip([.25,.8],[.8,1.45])];alt=[spin(r,g,'plain',False) for r,g in zip([.25,.8],[.8,1.45])]
  trace.update(A=z[0],B=z[1]);return z[1]['y']-z[0]['y'],alt[1]['y']-alt[0]['y'],trace
 if ID=='T426':
  z=spin(.8,1.45,'echo',True);alt=spin(.8,1.45,'echo',False)
  trace.update(readout=z,mechanical_trigger=c['trigger']);return z['y'],alt['y'],trace
 if ID=='T427':
  z=spin(.8,1.45,'meter',True);z0=spin(.8,1.45,'meter',False)
  trace.update(tagged=z,unrecorded=z0);return z['y']-z0['y'],0.,trace
 if ID=='G488':
  K=np.array([[2,-1,0],[-1,2,-1],[0,-1,2]],float);J=[np.array([imp[0],0,0]),np.array([0,0,-imp[1]])]
  if not local:
   w,U=np.linalg.eigh(K);w=np.sqrt(w)
   x=sum(U@((U.T@j)*np.sin(w*(T-t))/w) for t,j in zip(contact,J))
  else:
   z=np.zeros(6);start=0
   for t,j in zip(contact+[T],J+[np.zeros(3)]):
    s=solve_ivp(lambda u,y:np.r_[y[3:],-K@y[:3]],(start,t),z,rtol=2e-11,atol=1e-12);z=s.y[:,-1];z[3:]+=j;start=t
   x=z[:3]
  trace.update(mark_displacements=x.tolist());return 4+x[2]-x[0],4.,trace
 # Each local impulse injects a calibrated charge step via a pickup; oscillator then rings freely.
 L=1.7; C=1.;w=1/sqrt(L*C);dq=[imp[0],c['wiring']*imp[1]]
 if not local: current=sum(-q*w*sin(w*(T-t)) for t,q in zip(contact,dq))
 else:
  s=np.zeros(2);start=0
  for t,q in zip(contact+[T],dq+[0]):
   ans=solve_ivp(lambda u,z:[z[1],-z[0]/(L*C)],(start,t),s,rtol=2e-11,atol=1e-12);s=ans.y[:,-1];s[0]+=q;start=t
  current=s[1]
 trace.update(pickups=dq,coil_current=float(current));return .5*L*current*current,0.,trace
