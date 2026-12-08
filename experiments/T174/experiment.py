"""Organize prelaunch distributions, raw sensor tapes, branches and checkpoint comparisons."""
from common import *
from decode import decode
def spatial_forecast(s,S,H,cal):
 K=cal['spring']['stiffness_force_per_rod'];a=.55*s['L']+.16*S/K;b=.45*s['L']+.28*H/(1.4*K)
 return a+b,2*((1+.035*S)*a+(1+.23*H)*b)/3.2
def detector(returns,j):
 if len(returns)<2:raise ValueError('Missing second home crossing')
 survive=1.;out=[]
 for p,(q,v) in enumerate(returns[:2]):
  eff=(.22+.58*v/(.65+v))*(.76 if p==1 else 1.)
  out.append((('first','second')[p],q,v,survive*eff));survive*=1-eff
 return out+[('timeout',END,0.,survive)]
def summary(kind,tracks,rule):
 out={}
 if kind=='G237' or kind=='G236':
  for j,one in enumerate(tracks):
   if kind=='G237':
    for key,value in one['flow'].items():out[f'{j}/{key}']=value
   else:
    rod,rad=one['spatial']
    if rule=='vacuum_echo':rad=2*rod/3.2
    out[f'{j}/rod']=rod;out[f'{j}/radar']=rad
 else:
  bins={};sumA=0j;sumphi=0.;acc={}
  for j,one in enumerate(tracks):
   for x in one['outcomes']:
    lab=x['outcome'];w=x['outcome_weight'];a,b,z=x['A'],x['B'],x['phi'];t=x['q']
    if rule=='clock_only':
     a=push(one['rotor_free']*t);b=push(one['doublet_free']*t)
    if rule=='third_bias' and MAT[j]=='C':b=push(one['doublet_free']*t)*(b*push(-one['doublet_free']*t))**.55
    if rule in ('unsigned','final_net'):z=x[rule]
    if lab!='timeout':
     for tag in (lab,'all','material_'+MAT[j]):
      c=bins.setdefault(tag,np.zeros(3,complex));c+=np.array([w,w*a,w*b])
    sumA+=w*push(z);sumphi+=w*z
    for k in ('work','miss','no_capture','collision_heat','braking_heat','motor_work'):acc[k]=acc.get(k,0.)+w*x[k]
  if kind in ('T172','T173'):
   for tag,(total,a,b) in bins.items():
    if total.real<1e-4:continue
    for key,val in [('rotor',a/total),('doublet',b/total)]:out[tag+'/'+key]=val
    if kind=='T173':out[tag+'/yield']=total.real
   if kind=='T173':out.update(acc)
  else:
   out={'atom_fringe':push(sumphi) if rule=='mean_phase' else sumA,'atom_mean_phase':sumphi,'visibility':abs(push(sumphi) if rule=='mean_phase' else sumA)}
 return out

def run(mode):
 kind=Path('id.txt').read_text().strip();cal=calib()
 if mode=='forecast':
  from forecaster import input_tape,atom
 else:
  from laboratory import make,spatial
 allout=[];rawcross=[];termini=[];tapes=[];launches=[];stopdata=[];conds=[];controls=[];nettable=[]
 for name,s in CASES.items():
  for world in WORLDS:
   tracks=[]
   for j,lw in enumerate(WEIGHTS):
    key=base(name,world,j)
    if mode=='forecast':
     cross,ev,terminal,tape,returns,sol,pos,motor=input_tape(s,j,world,key,cal)
     atomval=lambda stop:atom(s,ev,pos,stop,cal)
     readref=ref
    else:
     cross,ev,terminal,tape,returns,sol,pos,motor,atomval,readref=make(s,j,world,key,cal)
    rawcross.extend(cross);termini.extend(terminal);tapes.extend(tape)
    radius=[r for r in cross if r['side']=='radius'];side=lambda sp,where:sum(r['signed_energy'] for r in cross if r['side']==where and r['species']==sp)
    flow={};check=0.
    for sp in ('stored','heat'):
     ps=[p for p in terminal if p['species']==sp];flow['release_'+sp]=sum(p['energy'] for p in ps)
     for side_name in ('inner','radius','outer'):flow['net_'+sp+'_'+side_name]=side(sp,side_name)
     for d,label in [(1,'out'),(-1,'in')]:flow[sp+'_'+label]=sum(r['energy'] for r in radius if r['direction']==d and r['species']==sp)
     for k in ('source_sink','inside_absorbed','outer_absorbed','escaped','flight_at_horizon'):
      flow[sp+'_'+k]=sum(p['energy'] for p in ps if p['terminal']==k)
     check+=abs(flow['release_'+sp]-sum(flow[sp+'_'+k] for k in ('source_sink','inside_absorbed','outer_absorbed','escaped','flight_at_horizon')))
    # Three separate one-shot crossing transducers debit local measurement batteries.
    flow['boundary_sensor_work']=.002*len(cross)
    S,H=side('stored','radius'),side('heat','radius')
    rd=spatial_forecast(s,S,H,cal) if mode=='forecast' else spatial(s,S,H,cal)
    item=dict(flow=flow,spatial=rd,rotor_free=cal['material']['rotor_free'],doublet_free=cal['material']['doublet_free'],outcomes=[])
    nettable.append(dict(key,**flow))
    for oi,(label,q,v,pw) in enumerate(detector(returns,j)):
     w=lw*pw;kin=.5*(cal['spring']['stiffness_force_per_rod']/cal['clock']['piston_frequency_per_reference_frequency']**2)*v*v
     stop=dict(key,outcome=label,outcome_weight=w,**readref(q),stop_encoder_count=encoder(pos(q),cal),detector_work=(4 if label=='first' else (5 if label=='second' else 3)),missed_visits=(0 if label=='first' else (1 if label=='second' else 2)))
     launches.append(stop)
     a,b=sol(q);phi=atomval(q)
     detector_spent=stop['detector_work'];heat=kin*3.5/4.5;brake=kin/4.5
     item['outcomes'].append(dict(outcome=label,outcome_weight=w,q=q,A=a,B=b,phi=phi,
      unsigned=phi+(-90*cal['source']['g227_kappa']/s['R']**2)*sum((abs(z)-z)*.5*(max(2*T-u,0)**2-2*max(T-u,0)**2) for u,sp,z in ev),
      final_net=phi+(-90*cal['source']['g227_kappa']/s['R']**2)*((S+H)*T*T-sum(z*.5*(max(2*T-u,0)**2-2*max(T-u,0)**2) for u,sp,z in ev)),
      work=detector_spent,miss=stop['missed_visits'],no_capture=int(label=='timeout'),collision_heat=heat,braking_heat=brake,motor_work=motor(q)))
     stopdata.append(dict(key,outcome=label,outcome_weight=w,rotor_re=a.real,rotor_im=a.imag,doublet_re=b.real,doublet_im=b.imag,atom_phase=phi,atom_re=math.cos(phi),atom_im=math.sin(phi),collision_heat=heat,braking_heat=brake,actuator_work=motor(q)))
     if mode=='held' and kind in ('T172','T173','T174'):
      ah,bh,ph=decode(tape,cross,cal,s,stop,MAT[j])
      for tag,val,obs in [('rotor',ah,a),('doublet',bh,b),('atom_fringe',push(ph),push(phi))]:
       err=abs(val-obs);conds.append(dict(key,outcome=label,outcome_weight=w,obs=tag,reconstruction_re=val.real,reconstruction_im=val.imag,observed_re=obs.real,observed_im=obs.imag,error=err,tolerance=.01,passed=int(err<.01)))
    controls.append(dict(key,closure_error=check,weight_error=abs(sum(x['outcome_weight'] for x in item['outcomes'])-lw),passed=int(check<1e-10 and abs(sum(x['outcome_weight'] for x in item['outcomes'])-lw)<1e-12)))
    tracks.append(item)
   rules={'T172':('matched','clock_only','third_bias'),'T173':('matched','clock_only','third_bias'),'T174':('matched','unsigned','final_net','mean_phase'),'G236':('matched','vacuum_echo'),'G237':('matched',)}[kind]
   if mode=='held':rules=('matched',)
   for r in rules:
    for k,z in summary(kind,tracks,r).items():
     z=complex(z);allout.append(dict(layout=name,world=world,model=r,obs=k,real=z.real,imag=z.imag))
 prefix='forecast-' if mode=='forecast' else ''
 write(prefix+'crossings.csv',rawcross);write(prefix+'piston.csv' if mode=='forecast' else 'piston-records.csv',tapes)
 write(prefix+'launches.csv',launches);write(prefix+'terminal.csv',termini);write(prefix+'flow.csv',nettable)
 write('predictions.csv' if mode=='forecast' else 'instrument.csv',allout)
 if mode=='held':
  write('outcome-readings.csv',stopdata);write('checks.csv',controls)
  if conds:write('conditional.csv',conds)
if __name__=='__main__':
 import sys;run(sys.argv[1])
