import json
from pathlib import Path
import numpy as np
from contact import analytic
def elasticity(pilots,f):
    # Solve force = k*x + b*x^3 from two independently loaded specimens.
    x=np.array([row[0] for row in pilots]);F=np.array([row[1] for row in pilots])
    k,b=np.linalg.solve(np.c_[x,x**3],F)
    lo=0.;hi=1.
    while k*hi+b*hi**3<abs(f): hi*=2
    for _ in range(64):
        mid=(lo+hi)/2
        if k*mid+b*mid**3<abs(f):lo=mid
        else:hi=mid
    return np.sign(f)*(lo+hi)/2
def forecast(c,cfg):
    dist={c['j']:1.}; gross=0.
    for _ in range(c['depth']):
        new={};p=joint=reading=0.
        for m,w in dist.items():
            for n,port,r in analytic(c['j'],m,np.radians(c['theta'])):
                if r<=1e-14:continue
                v=w*r;new[n]=new.get(n,0.)+v;p+=port*v;gross+=v*max(m-n,0)*c['scale']
                if cfg['kind_of_meter']=='spring':a=elasticity(cfg['standards'][c['material']],(m-n)*c['scale'])
                else:a=(c['j']-n)*c['scale']
                joint+=port*v*a;reading+=v*a
        dist=new
    # The spatial-blind comparator maps every contact to the same reference material reading.
    if cfg['kind_of_meter']=='spring' and c['material']!='stiff':
        ref=forecast(dict(c,material='stiff'),cfg)['candidate']
    else:ref=dict(port=p,meter=gross if cfg['kind_of_meter']=='work' else reading)
    return dict(candidate=dict(port=p,meter=reading),rival=ref,port_times_meter=joint)
if __name__=='__main__':
    cfg=json.loads(Path('inputs.json').read_text());Path('forecasts.json').write_text(json.dumps({c['name']:forecast(c,cfg) for c in cfg['cases']},indent=2)+'\n')
