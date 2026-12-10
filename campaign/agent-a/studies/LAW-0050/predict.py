"""Direct inventory forecasts. No event simulation or scored inputs."""
import csv
from itertools import product
from pathlib import Path
def write(name,rows):
    with Path(name).open('w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def expected(setting,boundary):
    out={}
    for j,stage in enumerate('mf',1):
        missing=0
        for clock,cost in zip('xyh',(12,20,15)):
            units=int(setting[clock+stage])
            missing+=cost*units
            out[stage+clock]=60000*j//cost-units-(int(setting['y_zero']) if clock=='y' else 0)
        seen=setting['container']=='material' or (boundary=='inclusive' and setting['container']=='reader')
        out[stage+'k']=missing if seen else 0
    return out

def hypothesis(branch,observed,view,lost):
    tags=['f'] if lost or view=='endpoint' else ['m','f']
    ids=[]
    for item in templates:
        if item['boundary']!=branch:continue
        if any(item[t+c]!=observed[t+c] for t in tags for c in 'xyh'):continue
        if view=='full':
            origin={observed[t+'k']-item[t+'k'] for t in tags}
            if len(origin)!=1 or abs(next(iter(origin)))>30:continue
        ids.append(item['hypothesis'])
    return '|'.join(sorted(ids)) or 'NONE'

with open('design.csv') as f: design=list(csv.DictReader(f))
templates=[dict(hypothesis=h['kind'],boundary=b,**expected(h,b)) for h in design if h['trained']=='1'
           for b in ('material','inclusive')]
write('catalog.csv',templates)
runs=[]
forecasts=[]
for i,(h,b,z,lost) in enumerate(product(design,('material','inclusive'),(-30,0,30),(0,1)),1):
    case=dict(id='r%03d'%i,kind=h['kind'],boundary=b,zero=z,lost=lost)
    runs.append(case)
    obs=expected(h,b)
    for t in 'mf':obs[t+'k']+=z
    out={'id':case['id'],**{k:('' if lost and k[0]=='m' else v) for k,v in obs.items()}}
    for v in ['endpoint','clocks','full']:out[v]=hypothesis(b,obs,v,lost)
    # Independently preregister each transfer's residual from unmeasured storage.
    # Positive = underprediction of Y ticks. No transfer when the contact is lost.
    miss=15 if h['kind']=='remote_Y' or (h['kind']=='reader_Y' and b=='material') else 0
    out['error']='' if lost else miss
    out['predict_dy']='' if lost else obs['fy']-obs['my']-miss
    out['blind_dy']='' if lost else 3000
    out['blind_error']='' if lost else obs['fy']-obs['my']-3000
    forecasts.append(out)
write('cases.csv',runs)
write('forecast.csv',forecasts)
