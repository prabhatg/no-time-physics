"""Score a frozen reader of anonymous relations against hidden embedding distances."""
import csv
import json
from collections import defaultdict
from itertools import product
from math import sqrt
from pathlib import Path

import numpy as np
from generator import sample,markers,lengths,materialize
from reader import read,enclosing

DESIGNS=list(product(('timelike','spacelike'),(.22,.36,.48),(0.,.50)))
DENSITIES=(256,1024,4096)
OBS=[markers(d,r,k) for k,d,r in DESIGNS]+[np.array([[.4,.3],[.4,.7]])]


def store(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
        for r in rows:
            w.writerow({k:format(v,'.11g') if isinstance(v,float) else v for k,v in r.items()})


def controls():
    rows=[];points=sample(97522,120)
    probes=[markers(.28,.1,k,(.35,.40)) for k in ('timelike','spacelike')]
    base,s,l,h,labels,original=materialize(points,probes,301)
    reference=[read(base,s,l,h,*p) for p in labels]
    for name,warp,seed in [('boost','boost',301),('relabel','none',907),('scale','scale',301),('distort','distort',301)]:
        g,sm,lo,hi,ids,coords=materialize(points,probes,seed,warp)
        for i,(a,b) in enumerate(ids):
            out=read(g,sm,lo,hi,a,b)
            # Exclusive counts are exchangeable under swapping endpoints; here IDs retain same named A,B.
            assert out==reference[i]
            if name!='relabel':assert g==base
            truth=lengths(coords[len(points)+2+2*i:len(points)+4+2*i]);calib=lengths(coords[len(points):len(points)+2])
            rows.append(dict(control=name,kind=('timelike','spacelike')[i],ordinary=len(points),
                             normalized_read=out['value'],truth=truth,reference=calib,normalized_truth=truth/calib,
                             order_comparison='permutation_isomorphism' if name=='relabel' else 'identical_matrix'))
    fixture=dict(past_hex=[hex(x) for x in base.past],future_hex=[hex(x) for x in base.future],
                 samples_hex=hex(s),lo=l,hi=h,probes=labels,expected=reference)
    Path('anonymous_fixture.json').write_text(json.dumps(fixture,indent=1)+'\n')
    for seed in range(24):
        p=sample(91+seed,30);g,sm,lo,hi,lab,_=materialize(p,[probes[1]],seed)
        assert enclosing(g,sm,lo,hi,*lab[0])[0]==enclosing(g,sm,lo,hi,*lab[0],prune=False)[0]
    store('embedding_controls',rows)
    return rows


def main():
    raw=[];comp=[];zero=[]
    for d,mu in enumerate(DENSITIES):
        for i in range(192):
            seed=8705000+10000*d+i
            g,mask,l,h,ids,_=materialize(sample(seed,mu),OBS,seed+1000000)
            for (kind,target,rap),(x,y) in zip(DESIGNS,ids):
                out=read(g,mask,l,h,x,y)
                assert out['kind']==('timelike' if kind=='timelike' else 'unrelated')
                base=dict(density=mu,replicate=i,type=kind,target=target,rapidity=rap)
                raw.append(dict(**base,**out))
                if i<24 and kind=='spacelike' and (target,rap) in ((.22,0.),(.36,.50),(.48,0.)):
                    cnt,p,f=enclosing(g,mask,l,h,x,y)
                    comp.append(dict(**base,sample_count=out['n'],minimal_count=cnt,past_front=p,future_front=f,
                                     enclosure=sqrt(cnt/out['n']),exclusive=out['value']))
            z=read(g,mask,l,h,*ids[-1]);zero.append(dict(density=mu,replicate=i,relation=z['kind'],value=z['value']))
        print('scored density',mu,flush=True)
    groups=defaultdict(list)
    for r in raw: groups[r['density'],r['type'],r['target'],r['rapidity']].append(r['value'])
    summary=[];frozen=[];metrics={}
    for (mu,k,d,eta),values in groups.items():
        v=np.array([x for x in values if x is not None]);errors=v/d-1
        bias=np.mean(errors);rmse=np.sqrt(np.mean(errors**2));se=np.std(errors,ddof=1)/sqrt(len(v))
        metrics[mu,k,d,eta]=(bias,rmse)
        summary.append(dict(density=mu,type=k,target=d,rapidity=eta,scored=len(v),unresolved=len(values)-len(v),
                            mean=v.mean(),relative_bias=bias,bias_mc_se=se,relative_rmse=rmse,
                            relative_error_q05=np.quantile(errors,.05),relative_error_q95=np.quantile(errors,.95)))
    for k,d,eta in DESIGNS:
        high=metrics[4096,k,d,eta];low=metrics[256,k,d,eta]
        for name,actual,limit in [('absolute_relative_bias',abs(high[0]),.035),('relative_rmse',high[1],.12),
                                  ('rmse_decreases',high[1]-low[1],0.)]:
            frozen.append(dict(test=name,type=k,target=d,rapidity=eta,value=actual,limit=limit,passed=actual<limit))
    for k,d in product(('timelike','spacelike'),(.22,.36,.48)):
        delta=abs(metrics[4096,k,d,0.][0]-metrics[4096,k,d,.50][0])
        frozen.append(dict(test='boosted_pair_bias_difference',type=k,target=d,rapidity=.5,value=delta,limit=.035,passed=delta<.035))
    assert all(z['value']==0. for z in zero)
    checks=controls()
    for r in checks:
        target=.28
        if r['control']=='distort':value=abs(r['normalized_truth']/target-1);ok=value>.2;limit=.2
        else:value=abs(r['normalized_truth']-target);ok=value<1e-12;limit=1e-12
        frozen.append(dict(test=r['control']+'_truth',type=r['kind'],target=target,rapidity=.1,value=value,limit=limit,passed=ok))
    store('readings',raw);store('summary',summary);store('enclosures',comp);store('null',zero);store('predictions',frozen)
    print('Frozen comparisons:',sum(bool(r['passed']) for r in frozen),'of',len(frozen),'passed.')

if __name__=='__main__':main()
