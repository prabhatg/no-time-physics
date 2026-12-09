"""Finite, calibrated clock transfer at two static Schwarzschild labs."""
import math
import numpy as np
from scipy.stats import chi2
C=['gain','strain','drift','recoil','heat','lag','visibility','opt_loss','full','phase_loss','pressure','hzA','hzB']
TRUTH=np.array([1.,0.,0.,.025,.095,.017,.982,.04,.027,.03,.032,.37,.31])
STDS=np.array([.0014,.0009,.00065,.00025,.0008,.00015,.0004,.0003,.0003,.00025,.0007,.000035,.000035])
LABEL=['conditional_X','conditional_Y','per_issued_X','per_issued_Y','pulse_ratio_A','pulse_ratio_B','loaded_span','survey_over_outer']
N=120000; REP=1200
def calib():
 rng=np.random.default_rng(178009);z=rng.normal(size=(192,len(C)));z[:,1]=.48*z[:,0]+math.sqrt(1-.48**2)*z[:,1];z[:,2]=-.38*z[:,0]+math.sqrt(1-.38**2)*z[:,2]
 vals=TRUTH+STDS*z
 return dict(columns=C,values=vals.tolist(),mean=vals.mean(axis=0).tolist(),cov=np.cov(vals.T).tolist(),sessions=192,fixtures={'gain':'unit reference fringe','strain':'loaded/deadweight pair','drift':'two stable receiver counters','recoil':'single-kick signed Ramsey phase','heat':'after/before hazard ratio from calibrated finite bath','lag':'detector delay in outer-reference units','visibility':'meter-on/off contrast','opt_loss':'receipt log per funded emission','full':'exhaustion monitor','phase_loss':'absorbed versus acknowledged tag','pressure':'phase versus applied pressure','hzA':'outer pulse yield per cycle','hzB':'second species yield per cycle'})
def configurations(ID):
 rows=[('outer1',12.,1.,1.,0.,1.,False),('outer2',12.,2.,1.,0.,1.,False),('inner1',6.,1.,1.,0.,1.,False),('inner2',6.,2.,1.,0.,1.,False),('same-radius swap',12.,1.,1.,1.,1.,True),('inner species swap',6.,1.,1.22,1.,1.,True),('loaded reference',6.,1.,1.,1.4,1.7,False)]
 if ID=='T471':rows+= [('early hazard switch',6.,1.,1.,.35,1.,False),('late hazard switch',6.,1.,1.,1.65,1.,False)]
 if ID=='T472':rows+= [('delayed source',6.,1.,1.,.4,1.,False),('idle source',12.,1.,1.,.4,1.,False)]
 if ID=='G533':rows+= [('soft dead load',6.,1.,1.,1.8,.65,False),('stiff dead load',6.,1.,1.,1.8,1.9,False)]
 if ID=='G534':rows+= [('intermediate survey',8.,1.,1.,1.7,.7,False),('remote survey',18.,1.,1.,1.7,.7,False)]
 return [dict(label=lbl,r=r,R=rate,Omega=om,load=load,material=material,swapped=swap,interval=5.5,switch=(load if 'hazard switch' in lbl else 1.0),rearm=(.6 if lbl=='delayed source' else 0.12 if ID=='T472' and r==6 else 0.),N=N,ruler_repeats=REP,seed=1780000+int(ID[1:])*23+i) for i,(lbl,r,rate,om,load,material,swap) in enumerate(rows)]
def model(c,theta,phase_rival=False,alt=None):
 gain,strain,drift,recoil,heat,lag,visibility,optloss,full,ploss,pressure,eA,eB=theta
 r=c['r'];z=math.sqrt((1-2/r)/(1-2/12));g=1/(r*r*math.sqrt(1-2/r));P=c['load']+g
 R=c['R']*z;om=c['Omega']*(1 if phase_rival else z)
 # Cases state R/Omega = 1 or 2 for their base preparations. Omega species swap changes that ratio.
 T=c['interval'];sw=min(c['switch']/z,T);s2=T-sw
 r2=R*(1-heat);ph=om*lag+recoil+pressure*P
 def arc(h,w,d):return h*(-np.expm1((-h+1j*w)*d))/(h-1j*w)
 coherence=arc(R,om,sw)+np.exp((-R+1j*om)*sw)*arc(r2,om,s2)
 pfire=1-math.exp(-R*sw-r2*s2);p=(1-full)*(1-ploss)*pfire
 cc=gain*visibility*np.exp(1j*ph)*coherence/pfire
 true_emit=[eB,eA] if c['swapped'] else [eA,eB];normal=[.31,.37] if c['swapped'] else [.37,.31]
 pulse=[(1-full)*(1-optloss)*z*e/(1+c['rearm']*e)/(1+drift) for e in true_emit]
 corrected=[pp/(nn*(1-.027)*(1-.04)) for pp,nn in zip(pulse,normal)]
 # Independent marked bar, then a wrap survey with a local calibrated stressed tape.
 L0=1.75;K=11*c['material'];span=L0+P/K+strain
 surveyed=(r/12)*(1+strain+.0008*P/c['material'])
 v=np.array([cc.real,cc.imag,p*cc.real,p*cc.imag,*corrected,span,surveyed],float)
 if alt=='fresh':
  return model(dict(c,switch=1.0),theta,False,None)
 if alt=='no-rearm':
  return model(dict(c,rearm=0.),theta)
 if alt=='reference-bar':v[6]=L0+P/11+strain
 if alt=='optical-survey':v[7]=z*(1+strain+.0008*P/c['material'])
 return v,p,np.array(pulse)
def forecast(ID,c,cal):
 theta=np.array(cal['mean']);s=np.array(cal['cov']);v,p,pr=model(c,theta)
 alt={'T470':'clock','T471':'fresh','T472':'no-rearm','G533':'reference-bar','G534':'optical-survey'}[ID]
 rival=model(c,theta,phase_rival=(alt=='clock'),alt=alt)[0]
 n=c['N'];noise=np.zeros((8,8))
 for j in range(2):
  m=v[j];noise[j,j]=(1-m*m)/(n*p);noise[j+2,j+2]=(p-(p*m)**2)/n;noise[j+2,j]=noise[j,j+2]=(1-m*m)/n
 for j,prob in enumerate(pr):noise[4+j,4+j]=v[4+j]**2*(1-prob)/(n*prob)
 noise[6,6]=.006**2/c['ruler_repeats'];noise[7,7]=.004**2/c['ruler_repeats']
 grad=np.array([(model(c,theta+np.eye(len(C))[k]*1e-6)[0]-model(c,theta-np.eye(len(C))[k]*1e-6)[0])/2e-6 for k in range(len(C))]).T
 # Fresh session variability on three correlated lab channels. Other calibration constants share uncertainty in their means.
 pred_cov=np.zeros_like(s);pred_cov[:3,:3]=s[:3,:3];pred_cov+=s/cal['sessions']
 cov=noise+grad@pred_cov@grad.T
 return dict(candidate=v.tolist(),rival=rival.tolist(),p_return=p,cov=cov.tolist(),calibration_jacobian=grad.tolist(),binomial_and_ruler_covariance=noise.tolist())
def acquire(ID,c,cal):
 rng=np.random.default_rng(c['seed']);th=TRUTH.copy();th[:3]=rng.multivariate_normal(TRUTH[:3],np.asarray(cal['cov'])[:3,:3]);gain,strain,drift,recoil,heat,lag,vis,optloss,full,ploss,pcoeff,eA,eB=th
 r=c['r'];z=math.sqrt(1-2/r)/math.sqrt(1-2/12);force=c['load']+1/(r*r*math.sqrt(1-2/r));n=c['N']
 # A randomized, balanced analyzer assignment. Separate pools provide N X and N Y per preparation.
 arm=rng.permutation(np.repeat([0,1],n));vals=[];issued={}
 for j in (0,1):
  m=int(np.sum(arm==j));spent=rng.random(m)<full; threshold=rng.exponential(size=m);R=z*c['R'];switch=c['switch']/z
  t=np.where(threshold<=R*switch,threshold/R,switch+(threshold-R*switch)/(R*(1-heat)))
  timed=t>c['interval'];lost=rng.random(m)<ploss;ok=~(spent|timed|lost)
  phase=c['Omega']*z*(t+lag)+recoil+pcoeff*force
  mean=gain*vis*(np.cos(phase) if j==0 else np.sin(phase))
  sign=np.where(rng.random(m)<(1+mean)/2,1,-1);signed=int(sign[ok].sum());cnt=int(ok.sum())
  vals.append((signed/cnt,signed/m));issued['XY'[j]]=dict(issued=m,returned=cnt,plus=int(np.sum(ok&(sign==1))),minus=int(np.sum(ok&(sign==-1))),absent=m-cnt,exhausted=int(spent.sum()),no_exchange_by_gate=int((~spent&timed).sum()),return_lost=int((~spent&~timed&lost).sum()))
 optics=[]
 for label,e,normal in zip('AB',([eB,eA] if c['swapped'] else [eA,eB]),([.31,.37] if c['swapped'] else [.37,.31])):
  exhausted=rng.binomial(n,full);live=n-exhausted;emit=rng.binomial(live,z*e/(1+c['rearm']*e)/(1+drift));recv=rng.binomial(emit,1-optloss)
  optics.append(recv/n/(normal*(1-.027)*(1-.04)));issued[label]=dict(issued=n,exhausted=int(exhausted),emitted=int(emit),received=int(recv),missed=int(emit-recv),no_emission=int(live-emit))
 M=c['ruler_repeats'];K=11*c['material']
 # Calibrated dead load deforms four real series elements, base fixed. Tip coordinate is read directly.
 mat=4*K*np.array([[2,-1,0,0],[-1,2,-1,0],[0,-1,2,-1],[0,0,-1,1.]])
 disp=np.linalg.solve(mat,[0,0,0,force])[-1];span=float(np.mean(1.75+disp+strain+rng.normal(0,.006,size=M)))
 # The hidden spherical surface sets the circumference. The observer counts full pitch units plus a last fractional mark.
 circumference=2*math.pi*r;pitch=1/(1+strain+.0008*force/c['material'])
 ticks=int(circumference/pitch);end=circumference/pitch-ticks
 survey=float(np.mean((ticks+end)/(2*math.pi*12)+rng.normal(0,.004,size=M)))
 issued['survey']=dict(mark_count=ticks,end_fraction=end,paired_repeats=M,bar_tip=span)
 out=[vals[0][0],vals[1][0],vals[0][1],vals[1][1],*optics,span,survey]
 return out,issued
