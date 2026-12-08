"""Infer source parameters from two finite support-force records by quadrature and root solving."""
import argparse
import csv
import json
import math
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import brentq
from predict import write

def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))

def lap(m,r):
    return math.sqrt(1-2*m/r)

def rod(m,lo,hi):
    return quad(lambda r:1/lap(m,r),lo,hi,epsabs=1e-13)[0]

def optical(m,lo,hi):
    return quad(lambda r:1/lap(m,r)**2,lo,hi,epsabs=1e-13)[0]

def support(m,r):
    return m/(r*r*lap(m,r))

def support_gradient(m,lo,hi):
    return (support(m,lo)-support(m,hi))/rod(m,lo,hi)

def source(path):
    cfg=json.loads((path/'source-tomography.json').read_text())
    geometry=cfg['short_geometry'];m=geometry['m'];a=geometry['a'];q=geometry['q']
    data=read(path/'short-meters.csv')
    inferred={}
    for channel,pair in cfg['channels'].items():
        vals={row['state']:(float(row['force_per_mass_lo'])-float(row['force_per_mass_hi']))/
              float(row['arm']) for row in data if row['meter']==channel}
        contrast=vals['after']-vals['before']
        inferred[channel]=[brentq(lambda mpost:support_gradient(mpost,*pair)-support_gradient(m,*pair)-contrast-e,
                                  .02,m,xtol=5e-15) for e in (-cfg['meter_error'],0,cfg['meter_error'])]
    def kapp(d):
        # Invert the finite proper energy release, rationalizing its positive root.
        n=lap(m,a)
        return 2*d/(q*(math.sqrt(n*n+2*d/a)+n))
    di=[m-x for x in inferred['inside']]
    du=[m-x for x in inferred['between']]
    k=kapp(di[1]);alpha=1-du[1]/di[1]
    k_bounds=min(map(kapp,di)),max(map(kapp,di))
    alpha_bounds=1-max(du)/min(di),1-min(du)/max(di)
    fit=cfg['fit']
    for left,right in [(k,fit['kappa']),(alpha,fit['trap_fraction']),*zip(k_bounds,fit['kappa_bounds']),*zip(alpha_bounds,fit['trap_bounds'])]:
        assert abs(left-right)<3e-10,(left,right)
    l,h=geometry['jr']
    contrast=lambda z:lap(z,l)-lap(z,h)
    scale=48*(contrast(m-di[1])-contrast(m))
    # For both timing witnesses H(t), infer the physical mass via root finding at 257 points.
    prev=[m,m]
    for j in range(257):
        t=j/256
        for c,v in enumerate((t,t+.8*math.sin(16*math.pi*t)/(16*math.pi))):
            z=brentq(lambda mass:contrast(mass)-contrast(m)-v*(contrast(m-di[1])-contrast(m)),
                     m-di[1]-1e-10,m+1e-10)
            assert z<=prev[c]+1e-10
            prev[c]=z
    normalized_mid=1.6/(16*math.pi)**2
    return k,alpha,dict(kappa=k,kappa_lower=k_bounds[0],kappa_upper=k_bounds[1],trap_fraction=alpha,
              trap_lower=alpha_bounds[0],trap_upper=alpha_bounds[1],short_phase_scale_rad=scale,
              midpoint_raw_phase_gap_rad=scale*normalized_mid,
              midpoint_nuisance_residual_rad=scale*normalized_mid/2,
              midpoint_symmetric_floor_rad=scale*normalized_mid/4,
              specified_absolute_phase_error_rad=cfg['clock_error'])

CASES={'flint':(.99,1.63,2.73,.158,5,(1.26,1.98)),'mica':(1.08,1.91,3.34,.208,7,(1.37,2.22))}
def endpoints(m1,m2,r,s,b):
    if r>=s:
        return rod(m2,r,b),2*lap(m2,r)*optical(m2,r,b),2*lap(m2,b)*optical(m2,r,b)
    c=lap(m2,s)/lap(m1,s)
    return (rod(m1,r,s)+rod(m2,s,b),
            2*lap(m1,r)*(optical(m1,r,s)+c*optical(m2,s,b)),
            2*lap(m2,b)*(optical(m1,r,s)/c+optical(m2,s,b)))

def main():
    p=argparse.ArgumentParser();p.add_argument('short',type=Path);p.add_argument('output',type=Path);args=p.parse_args()
    k,alpha,summary=source(args.short)
    write(args.output/'meter-check.csv',[summary])
    rows=[]
    for name,(a,s,b,m,q,rs) in CASES.items():
        e=k*q;drop=e*lap(m,a)+e*e/(2*a)
        for r in rs:
            pre=endpoints(m,m,r,s,b)
            for world,fr in [('split',alpha),('pass',0)]:
                post=endpoints(m-drop,m-(1-fr)*drop,r,s,b)
                rows.append(dict(layout=name,world=world,r=r,proper_rod_change=post[0]-pre[0],inner_radar_change=post[1]-pre[1],outer_radar_change=post[2]-pre[2]))
    write(args.output/'geometry-forecast.csv',rows)

if __name__=='__main__':main()
