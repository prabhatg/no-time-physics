import numpy as np,json
from itertools import product
from network import readings
from issue import digest,forecast,encode
from collections import defaultdict
metric=defaultdict(list)
fail=[]
def record(label,v,lim=1e-10):
    a=float(abs(v))
    metric[label].append(a)
    if a>=lim:fail.append([case,label,a])
def direct(case,N=4,dtype=np.complex128):
    p,e=readings(case,2,N,dtype)
    f=2*np.mean(np.exp(-2j*np.pi*np.arange(N)/N)*(p[...,1]-p[...,0]).sum((1,2)))
    return f,e,p
def flat(items):
    if isinstance(items,dict):
        for v in items.values():yield from flat(v)
    elif isinstance(items,list):
        for v in items:yield from flat(v)
    else:yield items
rows=[]
for r in json.load(open('predictions.json')):
    case=r['case']
    mode=case[-1]
    f,e,p=direct(case)
    record('ledger',max(r['err'],e))
    record('bound',r['radius'],.001)
    pred=complex(*r['full'])
    row=dict(case=case,F2=f,full=pred,hash=digest(p),ground=float(p[...,0].sum((1,2)).mean()))
    for name in ['bare','local','full','opposite']:
        v=abs(complex(*r[name])-f)
        row[name+'Error']=v
        record(mode+name,v,10 if name in ['bare','local'] or (mode=='context')==(name=='full') else 1e-10)
    if mode!='context':
        for a,b,c in product([-.0001,.0001],repeat=3):
            record('phaseCorners',pred*np.exp(1j*(a-b+c))-f,.001)
    if mode=='base':
        ref=r
        truth=f
        baseline=p
        unit=readings(case,1)[0]
        for N,t,k,lim in [(8,np.complex128,'fine',1e-10),(4,np.complex64,'single',1e-5)]:
            alt=forecast(case,N,t)
            altf,err,_=direct(case,N,t)
            record(k,max(err,alt['err'],abs(altf-f),abs(alt['full']-altf)),lim)
    else:
        record('units',np.max(abs(unit-readings(case,1)[0])))
        record('calibration',np.max(abs(np.array(list(flat(r['calibration'])))-np.array(list(flat(ref['calibration']))))))
        if mode=='gauge':
            record('gauge',np.max(abs(baseline-p)))
        else:
            record(mode+'Split',f-truth,10)
            record(mode+'Opposite',f+truth)
        if mode!='slip':record('loop',complex(*r['loop'])-complex(*ref['loop']))
    rows.append(row)
for name in ['slipSplit','contextSplit','contextfull']:
    if sum(v>.1 for v in metric[name])<16:fail.append(name)
if sum(v>.05 for v in metric['baselocal']+metric['sliplocal'])<16:fail.append('local')
json.dump(rows,open('bridge-records.json','w'),default=encode,indent=1)
print(json.dumps(dict(fail=fail,metrics={k:[len(v),min(v),max(v),sum(x>.05 for x in v),sum(x>.1 for x in v)] for k,v in metric.items()}),indent=1))
