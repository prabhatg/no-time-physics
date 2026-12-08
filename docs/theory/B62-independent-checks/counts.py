"""Re-evaluate the registered primary score denominators and per-candidate tests."""
import argparse
from collections import defaultdict
from pathlib import Path
from residence import read,write

GROUPS=[('T172','T173','T174','G236','G237'),('T175','T176','G238','G239','G240'),
        ('T177','T178','T179','G241','G242'),('T180','T181','G243','G244','G245')]
def index(rows,keys,val):
    return {tuple(r[k] for k in keys.split()):val(r) for r in rows}
def z(r):return complex(float(r['real']),float(r['imag']))
def count(e,d):
    out=defaultdict(list)
    def add(scope,w,m,err,tol,rc=None):
        if rc:
            assert abs(float(rc['error'])-err)<max(3e-8,1e-11*err)
            if 'passed' in rc:assert int(rc['passed'])==int(err<tol)
        out[scope,w,m].append(err/tol)
    if e in GROUPS[0]:
        actual=index(read(d/'instrument.csv'),'layout world obs',z)
        pred=index(read(d/'predictions.csv'),'layout world model obs',z)
        rows=read(d/'observations.csv')
        for r in rows:
            l,w,v,m,k=(r[x] for x in ('layout','observed_world','forecast_world','model','obs'))
            err=abs(actual[l,w,k]-pred[l,v,m,k]);tol=.01 if e.startswith('T') else .00012 if e=='G236' else 1e-8
            label=('own' if w==v else 'other_transport') if m=='matched' else m
            add('forecast',w,label,err,tol,r)
        assert len(rows)==len(pred)+sum(k[2]=='matched' for k in pred)
    elif e in GROUPS[1]:
        actual=index(read(d/'observations.csv'),'graph variant world reading',z)
        pred=index(read(d/'predictions.csv'),'graph variant model reading',z)
        scores=read(d/'scores.csv')
        for r in scores:
            g,v,w,m,k=(r[x] for x in ('graph','variant','world','model','reading'))
            add('network',w,m,abs(actual[g,v,w,k]-pred[g,v,m,k]),.01,r)
        assert len(scores)==len(pred)*2
        k='analyzer left_E right_E port final_Q';inp=index(read(d/'short-predictions.csv'),'model '+k,lambda r:float(r['predicted_mass']))
        held=index(read(d/'short-held.csv'),'world '+k,lambda r:int(r['count'])/int(r['launches']))
        rows=read(d/'short-scores.csv')
        for r in rows:
            w,m=r['world'],r['model'];key=tuple(r[t] for t in k.split())
            add('Q8',w,m,abs(held[(w,*key)]-inp[(m,*key)]),.01,r)
        assert len(rows)==len(inp)*2
    elif e in GROUPS[2]:
        axes={'A':('ax','ay'),'B':('bx','by'),'Bz':('bz',None),'E':('ex','ey'),'H':('hx','hy')}
        def pool(path):
            res={}
            for r in read(path):
                w,route,mat=r['world'],r['route'],r['material'];h=int(r['grant'])
                row={axis:complex(float(r[x]),float(r[y]) if y else 0) for axis,(x,y) in axes.items()};row['home']=float(r['home'])
                res[w,route,mat,h]=row
                t=res.setdefault((w,route,mat,0),dict.fromkeys(row,0.))
                for k,v in row.items():t[k]+=v
            return res
        actual=pool(d/'raw.csv');pred=pool(d/'forecast.csv');rows=read(d/'bins.csv')
        for r in rows:
            w,m,route,mat,phase=r['world'],r['model'],r['route'],r['material'],r['meter'];h=int(r['grant'])
            obs=actual[w,route,mat,h];p=pred[m,route,mat,h];assert obs['home']>=1e-6
            err=abs(obs[phase]/obs['home']-p[phase]/p['home']) if p['home']>0 else 2.
            add('receipt' if h else 'pool',w,m,err,.01,r)
        assert len(rows)==sum(v['home']>=1e-6 for v in actual.values())*len(axes)*len({k[0] for k in pred})
    else:
        obs=index(read(d/'observations.csv'),'case boundary observable',lambda q:(float(q['value']),float(q['sigma'])))
        pred=index(read(d/'predictions.csv'),'case boundary model observable',lambda q:(float(q['prediction']),float(q['sigma_cal'])))
        rows=read(d/'scores.csv')
        for r in rows:
            c,b,m,k=(r[t] for t in ('case','boundary','model','observable'));tol=.01
            if k.startswith('complex_'):
                tag=k.split('_')[1];a,y=(tag+'_x',tag+'_y') if e=='T180' else ('real'+tag,'imag'+tag)
                err=abs(complex(obs[c,b,a][0]-pred[c,b,m,a][0],obs[c,b,y][0]-pred[c,b,m,y][0]))
            else:
                val,s=obs[c,b,k];v,sc=pred[c,b,m,k];err=abs(val-v)
                if e=='G245':tol=2*(s+sc)
            add('empirical' if e=='G245' else 'forecast',b,m,err,tol,r)
        extra=len(set(k[:3] for k in pred))*(2 if e=='T180' else 3 if e=='T181' else 0)
        assert len(rows)==len(pred)+extra
    return [dict(experiment=e,scope=s,world=w,model=m,count=len(v),passed=sum(x<1 for x in v),worst_error_ratio=max(v))
            for (s,w,m),v in sorted(out.items())]
def main():
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('output',type=Path);p.add_argument('--working',action='store_true');a=p.parse_args();rows=[]
    for j,group in enumerate(GROUPS,59):
        for e in group:rows.extend(count(e,(a.root/f'work{j}' if a.working else a.root)/e))
    write(a.output,rows)
if __name__=='__main__':main()
