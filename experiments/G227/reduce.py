from common import *
import hashlib
def main():
 meter=read('short-meters.csv');clockdata=read('short-clock.csv');s=SHORT;m=s['m'];bound={};values={};bands=[]
 prior=json.loads(Path('b51-meter.json').read_text())['fit'];kp=prior['ci95']
 g206=json.loads(Path('short-work.json').read_text())['strong_contact'];assert g206['store_before_quanta']-g206['store_after_quanta']==s['q']
 for zone,p in RADII.items():
  levels={r['state']:(float(r['force_per_mass_lo'])-float(r['force_per_mass_hi']))/float(r['arm']) for r in meter if r['meter']==zone}
  v=levels['after']-levels['before']
  inv=lambda z:brentq(lambda d:S(m-d,p)-S(m,p)-z,0,.09)
  values[zone]=inv(v);bound[zone]=[inv(v+E_METER),inv(v-E_METER)]
  for alpha in (0.,.5):
   pred=[S(m-drop(k,4,s)*(1 if zone=='inside' else 1-alpha),p)-S(m,p) for k in kp]
   bands.append(dict(channel=zone,gate=-1,world='trap'+str(alpha),low=min(pred)-E_METER,high=max(pred)+E_METER,observed=v))
 invK=lambda d:brentq(lambda k:drop(k,4,s)-d,0,.02)
 k=invK(values['inside']);alpha=1-values['between']/values['inside']
 kb=list(map(invK,bound['inside']));ab=[1-bound['between'][1]/bound['inside'][0],1-bound['between'][0]/bound['inside'][1]]
 scores={}
 for typ in ('spread','central','alias'):
  errs=[]
  for j,r in enumerate(clockdata):
   u=float(r['u']);obs=float(r['phase_difference_rad']);pred=[clock(v,typ,u,D) for v in kb for D in (.99,1.01)]
   l,h=min(pred)-E_CLOCK,max(pred)+E_CLOCK;errs.append(max(l-obs,obs-h,0))
   bands.append(dict(channel='clock',gate=j,world=typ,low=l,high=h,observed=obs))
  scores[typ]=max(errs)
 allowed=[t for t in scores if scores[t]<1e-10];canonical='spread' if 'spread' in allowed else 'central'
 write('precision.csv',bands)
 dump('source-tomography.json',dict(schema='B55-deposition-v1',fit=dict(kappa=k,kappa_bounds=kb,trap_fraction=alpha,trap_bounds=ab,schedule=canonical,compatible_schedules=allowed),channels=RADII,cadence=.125,clock_error=E_CLOCK,meter_error=E_METER,short_geometry=s,retarded_duration_range=[.99,1.01],clock_exclusion_rad=scores,
   calibration_hashes={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ('short-work.json','b51-meter.json','short-meters.csv','short-clock.csv')}))
if __name__=='__main__':main()
