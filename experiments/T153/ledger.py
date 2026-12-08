"""Registered finite two-plane detector. Window clocks are local to each station."""
from common import *
from collections import defaultdict
def active(age):
 return 0. if age<GATES[0] or age>=GATES[2] else (1. if age<GATES[1] else .64)
def channel(age):return 'early' if age<GATES[1] else 'late'
def make_events(s,solver):
 branches=[]
 for h,start in enumerate(STARTS):
  for j,speed in enumerate(SPEEDS):
   vals=solver(start,speed)
   branches.append(dict(h=h,j=j,w=WEIGHTS[j]/3,vals=vals))
 return branches
def records(branches,world):
 # The neutral-gain rival is given the two matched plane yields for free.
 base=[];w=np.array([x['w'] for x in branches])
 armor=np.array([[active(z[3]) for z in x['vals']] for x in branches])
 for x in branches:base.append([active(z[3])*propensity(z[2],p) for p,z in enumerate(x['vals'])])
 base=np.asarray(base)
 if world=='equal_yield':
  gain0=(w@base[:,0])/(w@armor[:,0])
  first=armor[:,0]*gain0
  gain1=(w@((1-base[:,0])*base[:,1]))/(w@((1-first)*armor[:,1]))
  assert 0<=gain0<=1 and 0<=gain1<=1
  probs=np.column_stack([first,armor[:,1]*gain1])
 else:probs=base
 raw=[];tot=defaultdict(float);bins=defaultdict(lambda:np.zeros(3,complex))
 for x,ps in zip(branches,probs):
  reach=x['w'];tot['launches']+=reach;tot['preparation_work']+=reach*QDET
  for p,(z,pfire) in enumerate(zip(x['vals'],ps)):
   u,t,v,age,c1,c2,home=z;hit=reach*pfire;lost=reach-hit
   label=f'p{p}/{channel(age)}'
   for name in (label,'all'):
    bins[name]+=np.array([hit,hit*c1,hit*c2])
   tot['encounters']+=reach;tot['captures']+=hit;tot['missed_visits']+=lost
   # Sensing consumes a battery quantum. Capture costs two, one immediately heats the
   # sink and one holds the latch field. Reset sends that field to the heat sink.
   tot['sense_heat']+=reach*QDET;tot['trigger_heat']+=hit*QDET;tot['latch_field']+=hit*QDET
   tot['reset_heat']+=hit*QDET
   gamma=1/math.sqrt(1-v*v);tot['capture_kinetic_heat']+=hit*MASS_PROBE*(gamma-1)
   raw.append(dict(start_class=x['h'],speed_class=x['j'],plane=p,original_weight=x['w'],reach=reach,captured=hit,miss=lost,
       label=label,retarded_arrival=u,proper_carrier=t,detector_age=age,speed=v,spring_re=c1.real,spring_im=c1.imag,doublet_re=c2.real,doublet_im=c2.imag,home_departure_u=home))
   reach=lost
  tot['no_capture_launches']+=reach
 tot['detector_store_spent']=tot['preparation_work']+tot['sense_heat']+tot['trigger_heat']+tot['latch_field']
 tot['work_closure']=tot['detector_store_spent']-tot['preparation_work']-tot['sense_heat']-tot['trigger_heat']-tot['reset_heat']
 return raw,tot,bins
def selected(k,rows,world):
 raw,tot,bins=records(rows,world);out={}
 if k=='T152':
  for label,z in bins.items():
   if z[0].real<.005:continue
   for ix,name in [(1,'spring'),(2,'doublet')]:out[f'{label}/{name}']=z[ix]/z[0]
 elif k=='T153':
  for label in ['all','p0','p1']:
   z=sum((v for n,v in bins.items() if n.startswith(label+'/')),np.zeros(3,complex)) if label!='all' else bins['all']
   if z[0].real>0:
    out[label+'/yield']=z[0].real
    out[label+'/spring']=z[1]/z[0];out[label+'/doublet']=z[2]/z[0]
  for key in ('missed_visits','no_capture_launches','encounters','detector_store_spent','capture_kinetic_heat','work_closure'):
   out[key]=tot[key] if key in ('missed_visits','no_capture_launches','encounters') else tot[key]/QDET
 elif k=='T154':
  z=bins['all'];items=[(r['captured'],r['proper_carrier']) for r in raw]
  avg=sum(w*t for w,t in items)/z[0].real
  out['spring_common_interval']=ticks(1.8*avg) if world=='mean_interval' else z[1]/z[0]
  out['doublet_common_interval']=ticks(4.4*avg) if world=='mean_interval' else z[2]/z[0]
  out['mean_proper_interval']=avg
 return out,raw,tot
