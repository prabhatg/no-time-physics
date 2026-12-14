import json,math
from itertools import product
from collections import defaultdict
from hidden import issue
from infer import lookup
def read(k):return complex(*k) if isinstance(k,list) else k
metrics=defaultdict(list)
fail=[]
rows=[]
cal={}
def log(k,v,high=1e-11,low=-1):
    metrics[k].append(float(abs(v)))
    if not low<abs(v)<high:fail.append([k,float(abs(v)),case])
for item in json.load(open('second.json')):
    case=item['case']
    a,b,c,h,L,sig,p,x=case
    m=issue(case)
    z=lookup(m,L)
    log('pointer',z-m['K'])
    row=dict(case=case,read=m)
    if p in (0,1):
        cal[p]={key:m[key] for key in ['realPort','imagPort','S','coincidence']}
    else:
        anchor=lookup(cal[1],L)
        d=abs(anchor)
        coef=1j*math.sqrt(3)*h*h*(anchor/d)**2/(2*d)
        midpoint=sum(q*cal[k]['S']*lookup(cal[k],L) for k,q in [(1,p),(0,1-p)])
        def excess(e,f,g):
            return m['coincidence']+e-p*(cal[1]['coincidence']+f)-(1-p)*(cal[0]['coincidence']+g)
        C=excess(0,0,0)
        m['excess']=C
        joint=midpoint+coef*C
        original=midpoint+coef*(m['J']-(1-d*d)*(2*p-1))
        row.update(midpoint=midpoint,joint=joint,original=original)
        log('joint',joint-m['B'])
        log('originalError',original-m['B'],10)
        if x:
            log('midpointMiss',midpoint-m['B'],10,.1)
            log('jointSignal',C,10,.08)
        else:
            log('null',C)
            log('mixture',midpoint-m['B'])
        for eps in product([-.0001,.0001],repeat=3):
            log('noisy',midpoint+coef*excess(*eps)-m['B'],.001)
    for k,v in item['forecast'].items():log('analytic',m.get(k,0)-read(v))
    rows.append(row)
    if sig==1:
        other=next(r['read'] for r in rows if r['case']==case[:5]+[-1,p,x])
        for key in ['K','A','C','S','J','upper','flag','realPort','imagPort','divert']:
            log('match',m[key]-other[key])
        if x:log('split',m['B']-other['B'],10,.2)
        else:log('noSplit',m['B']-other['B'])
json.dump(rows,open('joint.json','w'),default=lambda x:[x.real,x.imag],indent=1)
print(json.dumps(dict(rows=len(rows),fail=fail,
    metrics={k:[len(v),min(v),max(v)] for k,v in metrics.items()}),indent=1))
