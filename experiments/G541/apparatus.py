"""A finite-state first-return apparatus with thermal feedback and explicit branch memory."""
import math
import numpy as np
def cal():return dict(force_quantum=1,receiving_marks=[1.2,1.52,2.,2.64,3.44],marked_law='2+0.56*j+0.08*j^2',proper_spectroscopy_omega=.72,return_loss=.12,initial_state=['cold',0],maximum_abs_strain=2)
def configs(ID):
 rows=[('neutral',1,1,1,0.,0.),('slow reservoir',.5,.85,1.2,.43,.7),('matched speed',1,.85,1.2,.43,.7),('fast reservoir',2,.85,1.2,.43,.7),('strong right drive',1,2.8,.65,.72,1.),('strong left drive',1,.5,2.3,.55,1.),('hot recapture',1.4,1.4,1.8,-.7,1.),('depleted link',1,2.8,.65,.72,1.)]
 return [dict(label=n,speed=s,a=a,b=b,theta=t,drive=d,gate=(.1 if n=='depleted link' else 9),seed=181000+int(ID[1:])*37+i) for i,(n,s,a,b,t,d) in enumerate(rows)]
def calculate(ID,c,local,ignore=False):
 # Source labels enforce a physical switch into the hot state on A and back to cold on B.
 flag=(ID=='G541');states=[(s,j,h) for s in (0,1) for j in range(-2,3) for h in range(2 if flag else 1)];idx={x:i for i,x in enumerate(states)};N=len(states)
 terminal=np.zeros((N,5),complex);P=np.zeros((N,N),complex);P0=np.zeros((N,N));S=np.zeros((N,5))
 for i,(s,j,h) in enumerate(states):
  # Positive transition frequencies enter only by ratios when the observer reads event increments.
  a=c['a']*(1+.44*s);b=c['b']*(1-.29*s);switch=.14+.07*(1-s);ret=.49/(1+.18*j*j);lost=.12
  if ID=='G542': ret=0.
  tot=a+b+switch+ret+lost; speed=c['speed'];osc=.72*(1+.3*s)
  factor=tot*speed/(tot*speed-1j*osc) if ID=='T479' else 1.
  for src,rate,sg,dest in [('A',a,1,1),('B',b,-1,0),('bath',switch,0,1-s)]:
   step=sg if (c['drive'] or ID=='G542') else 0
   k=min(2,max(-2,j+step));jam=(step!=0 and k==j);hh=int(flag and (h or jam));ww=rate/tot
   ph=(c['theta']*(1 if sg>0 else -.65)*(1+.28*s) if sg!=0 else 0.) if ID=='T478' else 0.
   # G542 physical end switches are at ±2; neutral symmetric control has symmetric rates and passive thermal coupling.
   if ID=='G542' and abs(k)==2:
    S[i,k+2]+=ww;terminal[i,k+2]+=ww
   else:
    desti=idx[(dest,k,hh)];P0[i,desti]+=ww;P[i,desti]+=ww*factor*np.exp(1j*ph)
  S[i,j+2]+=ret/tot
  if ID=='G541':terminal[i,j+2]+=(2*h-1)*ret/tot
  else:terminal[i,j+2]+=factor*ret/tot
 start=idx[(0,0,0)]
 def eventual(Q,D):
  if not local:return np.linalg.solve(np.eye(N)-Q,D)[start]
  mass=np.zeros(N,dtype=Q.dtype);mass[start]=1;out=np.zeros(D.shape[1],dtype=D.dtype)
  for level in range(2500):
   out+=mass@D;mass=mass@Q
   if np.abs(mass).sum()<2e-14:break
  else:raise RuntimeError('remaining exact-history mass above cutoff')
  return out
 marks=np.arange(-2,3,dtype=float);parts=eventual(P0,S);success=float(parts.sum());distr=parts/success
 val=eventual(P,terminal).sum().real/success
 trace=dict(p_gate=success,rendezvous=1,terminal_mark_probability=distr.tolist(),return_prob=success,path_cutoff=2e-14)
 if ID in ('T478','T479','G541'):return float(val),trace
 if ID=='G540':
  lengths=2+.56*marks+.08*marks**2;v=float(lengths@distr);trace.update(mark_values=lengths.tolist(),readout_variance=float((lengths-v)**2@distr))
  return v,trace
 return float(distr[-1]-distr[0]),trace
def measure(ID,c,local):
 val,trace=calculate(ID,c,local);z=np.array(trace['terminal_mark_probability'])
 if ID=='T478':
  # Competing clock replaces a random angular history by the phase of its mean.
  # Derivative of the characteristic function at zero from linear reward equations, independent of observed data.
  n=10;Q=np.zeros((n,n));R=np.zeros(n);D=np.zeros((n,n)); ix=lambda s,j:5*s+j+2
  for s in (0,1):
   for j in range(-2,3):
    i=ix(s,j);a=c['a']*(1+.44*s);b=c['b']*(1-.29*s);sw=.14+.07*(1-s);rt=.49/(1+.18*j*j);tot=a+b+sw+rt+.12
    for dest,k,rate,ang in [(1,min(2,j+int(bool(c['drive']))),a,c['theta']*(1+.28*s)),(0,max(-2,j-int(bool(c['drive']))),b,-.65*c['theta']*(1+.28*s)),(1-s,j,sw,0)]:
     Q[i,ix(dest,k)]+=rate/tot;D[i,ix(dest,k)]+=rate/tot*ang
    R[i]=rt/tot
  W=np.linalg.solve(np.eye(n)-Q,R);mean=np.linalg.solve(np.eye(n)-Q,D@W)[ix(0,0)]/W[ix(0,0)]
  alt=math.cos(mean);trace.update(conditional_mean_angle=float(mean))
 elif ID=='T479':alt=calculate(ID,dict(c,speed=1.),False)[0]
 elif ID=='G540':m=float(np.arange(-2,3)@z);alt=2+.56*m+.08*m*m if c['drive'] else 2.
 elif ID=='G541':alt=-1.
 else:
  # The area asymmetry of the two ports is calibrated on a quiet equal-stream specimen; only the portal bias is carried.
  alt=calculate(ID,dict(c,a=1.,b=1.),False)[0]
 return val,alt,trace
def protocol(ID):
 return {'T478':'A and B receipts apply signed rotations and submit new cold/hot states. An independent local arbiter ends the chain by a material return or a failed relay. Read the signed X analyzer at the first return. Its coherence is the conditional characteristic function of the event history. A tilted embedded chain solves the exact forecast; the evaluator sums all admitted histories to a frozen tail bound. The rival takes the cosine after replacing the angle by its conditional mean.','T479':'Mount a second untriggered two-level oscillator with a separately calibrated spectrum on the same matter Markov system. It accrues phase through exponential waits and is stopped by the first local return. For each transition integrate the waiting-time phase explicitly. Compare common rescalings of all contact and absorption rates while leaving this independent frequency fixed.','G540':'An actually marked five-position nonlinear ruler records its strain level j at first return. Every accepted issue supplies one physical span from 2+0.56j+0.08j². Forecast the full conditional marked distribution, and separately measure its mean from the returned records. The rival applies the marked law only after averaging the strain.','G541':'Enable a calorimetric latch that records the first rejected stress kick at a saturated end mark. Read its signed binary value at the physical return; further jams cannot retrigger. The matrix includes a separate latch bit, rather than inferring the heat record from terminal deformation.','G542':'Replace the usual species-sensitive internal return switch with a physical left/right end contact. The first arriving end stops the preparation. Read signed right-minus-left probability, conditional on reaching either end before a lost record. A quiet equal-stream test calibrates a fixed boundary bias against the proposed condition-dependent transport.'}[ID]
