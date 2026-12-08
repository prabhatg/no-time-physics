"""Instrument reporting and file formats. No hidden scattering or detector parameters."""
import csv, gzip, io, itertools, json, math
from pathlib import Path
import numpy as np
ROUTES={"amber":5,"violet":7}
N=12
TOL=.01
MASS_MIN=1e-6
ZLABS=("a","b","e","h")
COMP=("mass","a","b","e","h","visits","seen","latch","released","absorbed","kinetic_delta","replenish","strong")
COL=("home","bypass","blank","timeout","ax","ay","bx","by","ex","ey","hx","hy","reads","arms","progress","missed_returns","missed_launches","released","absorbed","kinetic_delta","replenish","lifted","strong","rod_mass","external_drive","reset_heat","cycle_work")
def dump(fn,rows):
    rows=list(rows)
    f=io.StringIO(newline=''); w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
    for r in rows:w.writerow({k:format(v,'.12g') if isinstance(v,(np.floating,float)) else v for k,v in r.items()})
    d=f.getvalue().encode()
    Path(fn).write_bytes(gzip.compress(d,mtime=0) if str(fn).endswith('.gz') else d)
def load(fn):
    d=Path(fn).read_bytes()
    return list(csv.DictReader(io.StringIO((gzip.decompress(d) if str(fn).endswith('.gz') else d).decode())))
def setup(id):
    return ({
        'T132':(['finite'],['finite','replenished']),
        'T133':(['finite','shift'],['finite','shift']),
        'T134':(['finite','replenished'],['finite','replenished']),
        'G196':(['finite','replenished'],['finite','replenished']),
        'G197':(['plain','braced'],['plain','braced']),
    })[id]
def init_gates(n):
    return (2,-1,-2,1,-2,2,-1)[:n]
def opening(row,den):
    return {z:complex(float(row[z+'x']),float(row[z+'y']))/den for z in ZLABS}
def raw_row(case,route,det,t):
    return dict(world=case,route=route,detector=det,bin=t,**dict.fromkeys(COL,0.))
def meter(hist,arm,age):
    # f is mass that fires on this receipt. g are unconditional transient pointer masses thereafter.
    return hist[age] if arm and age>=0 else (0.,1.,0.)
def readout(buckets,route,world,cal,hist,spans):
    # A receipt at H has already reached home even when no capture is recorded.
    # Separate courier contributes only its first-home distribution.
    stop=buckets[-1]
    arm_prior={}
    for (r,pad,latch),v in stop.items():arm_prior[r]=arm_prior.get(r,0.)+v[0].real
    assert abs(sum(arm_prior.values())-1)<1e-10
    out=[]
    for det in ('encounter','independent'):
        for t,bucket in enumerate(buckets,1):
            row=raw_row(world,route,det,t)
            for (r,pad,latch),v in bucket.items():
                m=v[0].real
                for s,ps in ([(r,1.)] if det=='encounter' else arm_prior.items()):
                    armed=s>0 and s<=t
                    fire,z,o=meter(hist,armed,t-s)
                    surv=z+o if t==N else 0.
                    end=fire+surv
                    h=fire*cal['eff']*(pad=='H')
                    by=fire*cal['eff']*(pad=='B')
                    for k,val in [('home',h),('bypass',by),('blank',fire-h-by),('timeout',surv),('reads',fire),('arms',float(armed)*end),('progress',2*fire+(o if t==N else 0.)),('lifted',latch*end),('rod_mass',spans[latch]*end)]:
                        row[k]+=ps*m*val
                    for k,val in zip(ZLABS,v[1:5]):
                        row[k+'x']+=ps*h*val.real;row[k+'y']+=ps*h*val.imag
                    row['missed_returns']+=ps*(v[5].real*end-m*h)
                    row['missed_launches']+=ps*(v[6].real*end-m*h)
                    for key,idx in [('released',8),('absorbed',9),('kinetic_delta',10),('replenish',11),('strong',12)]:row[key]+=ps*v[idx].real*end
            row['external_drive']=.2*row['arms']+.07*row['reads']+.13*row['home']+.21*row['bypass']
            row['reset_heat']=row['progress']+.2*row['arms']
            row['cycle_work']=row['progress']+row['external_drive']
            out.append(row)
    return out
