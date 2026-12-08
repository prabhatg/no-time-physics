"""Evaluate simultaneous marginal and joint moment feasibility from released raw records."""
import argparse
import csv
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path
from phase import bounds,status

COLUMNS=('home','bypass','blank','timeout','ax','ay','bx','by','ex','ey','hx','hy')
def load(path):
    opener=gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt') as handle:return list(csv.DictReader(handle))
def save(path,rows):
    with path.open('w') as handle:
        out=csv.DictWriter(handle,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows({k:format(v,'.12g') if isinstance(v,float) else v for k,v in r.items()} for r in rows)
def main(source,out):
    out.mkdir(parents=True,exist_ok=True)
    by=defaultdict(list)
    for r in load(source):
        by[r['world'],r['route'],r['detector']].append(r)
    tables=[];certs=[];summary=[]
    for (world,route,detector),data in sorted(by.items()):
        # Ordinal 0 is reserved for any separately reported, already-pooled reading.
        singles=[r for r in data if int(r['bin'])>0]
        assert len(singles)==len({int(r['bin']) for r in singles})
        aggregate={k:sum(float(r[k]) for r in singles) for k in COLUMNS}
        norm=sum(aggregate[k] for k in COLUMNS[:4])
        assert abs(norm-1)<1e-9,(world,route,detector,norm)
        for old in [r for r in data if int(r['bin'])==0]:
            for k in COLUMNS:assert abs(float(old[k])-aggregate[k])<1e-9
        this=[]
        for r in singles+[dict(bin=0,**aggregate)]:
            mass=float(r['home'])
            if mass<1e-6:continue
            a,b,e,h=(complex(float(r[x+'x']),float(r[x+'y']))/mass for x in ('a','b','e','h'))
            assert max(map(abs,(a,b,e,h)))<1+1e-8
            # Noisy decimal quadratures can print a real coherence just above one.
            rms=math.sqrt(max(0,2-2*h.real))
            row=dict(world=world,route=route,detector=detector,bin=int(r['bin']),home_mass=mass,
                     disk_excess=abs(b-a*a)+abs(a)**2-1,exchange_gap=abs(a-e),
                     harmonic2_real=h.real,harmonic2_imag=h.imag,rms_history_error=rms)
            for kind,exchange in [('marginal',None),('joint',e)]:
                lo,hi,atoms,res=bounds(a,b,exchange)
                row.update({kind+'_lower':lo,kind+'_upper':hi,kind+'_status':status(lo,hi)})
                for i,(w,z) in enumerate(atoms):
                    certs.append(dict(world=world,route=route,detector=detector,bin=int(r['bin']),
                                      fit=kind,atom=i,weight=float(w),unit_real=float(z.real),
                                      unit_imag=float(z.imag),reconstruction_residual=float(res)))
            this.append(row);tables.append(row)
        eligible=[r for r in this if r['bin']>0]
        summary.append(dict(world=world,route=route,detector=detector,eligible_bins=len(eligible),
             missing_forecast_not_scored='independent feasibility audit',home_mass=aggregate['home'],
             marginal_excluded=sum(r['marginal_status']=='excluded' for r in eligible),
             marginal_compatible=sum(r['marginal_status']=='compatible' for r in eligible),
             joint_excluded=sum(r['joint_status']=='excluded' for r in eligible),
             joint_compatible=sum(r['joint_status']=='compatible' for r in eligible),
             inconclusive_joint=sum(r['joint_status']=='unresolved' for r in eligible),
             rms_bins_over_001=sum(r['rms_history_error']>.01+1e-9 for r in eligible),
             max_rms=max([r['rms_history_error'] for r in eligible],default=0),
             max_joint_lower=max([r['joint_lower'] for r in eligible],default=0),
             max_disk_excess=max([r['disk_excess'] for r in eligible],default=0)))
    save(out/'phase-bins.csv',tables);save(out/'phase-witnesses.csv',certs);save(out/'phase-summary.csv',summary)
    assert tables and certs
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('raw',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();main(args.raw,args.out)
