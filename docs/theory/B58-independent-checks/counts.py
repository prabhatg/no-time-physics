"""Recompute all registered numerical comparison counts from prediction and held data."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
from gravity import read
from predict import write

GROUPS=[('T162','T163','T164','G226','G227'),('T165','T166','G228','G229','G230'),
        ('T167','T168','T169','G231','G232'),('T170','T171','G233','G234','G235')]
def z(r):return complex(float(r['real']),float(r['imag']))
def process(e,root):
    rows=[];d=root/e
    if e in GROUPS[0]+GROUPS[1]:
        grav=e in GROUPS[0]
        batchkeys=('layout',) if grav else ('graph','variant')
        obs='obs' if grav else 'reading'
        def key(r):return tuple(r[k] for k in (*batchkeys,obs))
        src=read(d/'predictions.csv');pr={(key(r),r['model']):z(r) for r in src}
        data=read(d/('instrument.csv' if grav else 'observations.csv'))
        actual={(key(r),r['world']):z(r) for r in data}
        scores=read(d/('observations.csv' if grav else 'scores.csv'))
        for r in scores:
            k=key(r);w=r['world'];m=r['model'];err=abs(actual[k,w]-pr[k,m])
            tol=float(r['tolerance']) if grav else .01
            assert abs(err-float(r['error']))<2e-9
            assert (err<tol)==bool(int(r['passed']))
            rows.append((w,m,'primary',err,tol))
        expected=len(pr)*2
    elif e in GROUPS[2]:
        def means(path):
            a={(r['world'],r['route'],int(r['receipt'])):r for r in read(path)}
            for w,r in sorted(set((w,r) for w,r,j in a)):
                a[w,r,0]={f:sum(float(a[w,r,j][f]) for j in range(1,9)) for f in ['home',*fields]}
            return a
        fields=['ax','ay','bx','by','ex','ey','hx','hy','bz']
        actual=means(d/'raw.csv');pr=means(d/'forecast.csv')
        ab={'A':(0,1),'B':(2,3),'E':(4,5),'H':(6,7),'Z':(8,None)}
        def phase(r,tag):
            j,k=ab[tag];return complex(float(r[fields[j]]),0 if k is None else float(r[fields[k]]))/float(r['home'])
        eligible_count=sum(float(r['home'])>=1e-6 for r in actual.values())
        scores=read(d/'bin-scores.csv')
        for r in scores:
            w,m,route,j,tag=r['world'],r['model'],r['route'],int(r['receipt']),r['meter']
            a,b=actual[w,route,j],pr[m,route,j];assert float(a['home'])>=1e-6
            err=abs(phase(a,tag)-phase(b,tag)) if float(b['home'])>0 else 2.
            assert abs(err-float(r['error']))<3e-9
            rows.append((w,m,'pooled' if j==0 else 'receipt',err,.01))
        expected=eligible_count*len(set(w for w,r,j in pr))*5
    else:
        data=read(d/'observations.csv');src=read(d/'predictions.csv')
        obs={(r['case'],r['world'],r['resolution'],r['observable']):(float(r['value']),float(r['sigma_device'])) for r in data}
        pr={(r['case'],r['model'],r['observable']):(float(r['forecast']),float(r['sigma_cal'])) for r in src}
        mods={r['model'] for r in src};cfg=json.loads((d/'design.json').read_text())
        cal=json.loads((d/'calibration.json').read_text());scores=read(d/'scores.csv')
        for r in scores:
            c,w,res,m,tag=r['case'],r['world'],r['resolution'],r['model'],r['observable']
            if e=='T171':
                y,s=zip(*(obs[c,w,res,t] for t in ('angle0','angle1')))
                mu=np.array([pr[c,m,t][0] for t in ('angle0','angle1')])
                rest=np.array(cfg['rest_rates'])*sum(x[0] for x in next(v['pulses'] for v in cfg['cases'] if v['name']==c))
                v=(np.array([pr[c,'shared',t][0] for t in ('angle0','angle1')])-rest)/cal['chi']
                scale=1 if m=='shared' else 1.12
                cov=s[0]**2*np.array([[1,cfg['joint_corr']],[cfg['joint_corr'],1]])+(scale*cal['sigma'])**2*np.outer(v,v)
                delta=np.array(y)-mu;err=delta@np.linalg.solve(cov,delta);tol=5.99146455
            elif tag=='complex_reunion_modulus':
                err=abs(sum(mult*(obs[c,w,res,t][0]-pr[c,m,t][0]) for t,mult in [('fringe_x',1),('fringe_y',1j)]));tol=.01
            else:
                y,s=obs[c,w,res,tag];f,sp=pr[c,m,tag];err=abs(y-f);tol=2*np.hypot(s,sp) if e=='G235' else .01
            assert abs(err-float(r['error']))<2e-8 and (err<tol)==bool(int(r['passed']))
            rows.append((w,m,'primary',err,tol))
        expected=len(obs)*len(mods)//(2 if e=='T171' else 1)
        if e=='T170':expected+=len(set((k[0],k[1]) for k in obs))*len(mods)
    assert len(rows)==expected,(e,len(rows),expected)
    bins=defaultdict(list)
    for w,m,scope,x,t in rows:bins[w,m,scope].append(x/t)
    return [dict(experiment=e,world=w,model=m,scope=scope,comparisons=len(v),passed=sum(float(x)<1 for x in v),
                 peak_error_over_tolerance=max(v)) for (w,m,scope),v in sorted(bins.items())]
def main():
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('output',type=Path);p.add_argument('--working',action='store_true');a=p.parse_args()
    rows=[]
    for j,group in enumerate(GROUPS):
        for e in group:rows.extend(process(e,a.root/f'work{55+j}' if a.working else a.root))
    write(a.output,rows)
if __name__=='__main__':main()
