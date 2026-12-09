import csv,sys,json,importlib
from pathlib import Path
from collections import defaultdict
import numpy as np
cfg=json.loads(Path('study.json').read_text())
b=importlib.import_module('b'+str(cfg['batch']))
i=cfg['index']
def put(name,cols,rows):
    with open(name,'w',newline='') as f:
        out=csv.writer(f,lineterminator='\n');out.writerow(cols)
        for r in rows:out.writerow([format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in r])
def forecast():
    rows=[]
    for rule in b.RULES[i]:
        for case,key,value,tol in b.run(i,rule):rows.append((case,key,rule,value,tol))
    put('forecast.csv',['case','reading','rule','prediction','tolerance'],rows)
def score():
    obs=list(b.run(i,'observe'))
    seen={(c,k):(v,tol) for c,k,v,tol in obs}
    assert len(seen)==len(obs)
    put('observations.csv',['case','reading','observed','tolerance'],obs)
    rows=[];groups=defaultdict(list)
    with open('forecast.csv') as f:
        for r in csv.DictReader(f):
            c,k,rule=r['case'],r['reading'],r['rule'];v,tol=seen[c,k];p=float(r['prediction'])
            assert np.isclose(tol,float(r['tolerance']))
            err=abs(p-v);h=int(err<=tol);groups[rule].append((h,err,err/tol))
            rows.append((c,k,rule,p,v,err,tol,h))
    assert all(len(g)==len(seen) for g in groups.values())
    put('scores.csv',['case','reading','rule','prediction','observed','error','tolerance','pass'],rows)
    totals=[(rule,len(v),sum(x[0] for x in v),max(x[1] for x in v),max(x[2] for x in v)) for rule,v in groups.items()]
    put('summary.csv',['rule','count','passed','max_error','max_scaled_error'],totals)
    bars=[]
    for j,(rule,n,h,*_) in enumerate(totals):
        y=64+40*j
        bars.append(f'<text x="12" y="{y}">{rule}</text><rect x="192" y="{y-12}" width="{215*h/n:.2f}" height="14" fill="#176e76"/><text x="426" y="{y}">{h}/{n}</text>')
    Path('figure.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="540" height="190"><title>'+cfg['id']+' model scores</title><rect width="540" height="190" fill="white"/><g font-family="sans-serif" fill="#163242"><text x="12" y="27">'+cfg['id']+' · Readings within tolerance</text>'+''.join(bars)+'</g></svg>\n')
if __name__=='__main__':{'forecast':forecast,'score':score}[sys.argv[1]]()
