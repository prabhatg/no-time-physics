"""Closed-form local intervention forecasts; this module reads short calibrations only."""
import argparse
import csv
import json
import math
from pathlib import Path

def save(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
        w.writerows({k:format(v,'.13g') if isinstance(v,float) else v for k,v in r.items()} for r in rows)
def calculate(cal):
    out=[]
    def add(platform,probe,model,label,first,reverse,se=0.):
        out.append(dict(platform=platform,probe=probe,material=model,analyzer=label,
                        AB=first,BA=reverse,gap=first-reverse,half_gap=abs(first-reverse)/2,
                        gap_one_sigma=se,excludes_one_value_at_001=int(abs(first-reverse)>.02)))
    for mode,p,q in [('forced',1.,1.),('proposal',cal['p'],cal['q'])]:
        # Value is the probability of detecting a +1 in the final slot.
        v=p*q
        sd=math.hypot(q*cal['p_sigma'],p*cal['q_sigma']) if mode=='proposal' else 0.
        add('momentum','shared',mode,'last_plus',v,0.,sd)
        add('momentum','disjoint',mode,'last_plus',q,q)
        add('momentum','equal',mode,'last_plus',0.,0.)
    t=cal['theta'];a=.88*t;b=.73*t
    signal=math.sin(a)*math.sin(b)
    derivative=.88*math.cos(a)*math.sin(b)+.73*math.sin(a)*math.cos(b)
    se=abs(derivative)*cal['theta_sigma']
    add('spin','polarized_mobile','quantum','mobile_Z',0.,signal,se)
    add('spin','singlet','quantum','reference_X_mobile_Z',0.,-signal,se)
    for prep in ('singlet_local','disjoint','same_axis'):
        add('spin',prep,'quantum','mobile_Z',0.,0.)
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cal',type=Path);p.add_argument('pred',type=Path)
    a=p.parse_args();save(a.pred,calculate(json.loads(a.cal.read_text())))
