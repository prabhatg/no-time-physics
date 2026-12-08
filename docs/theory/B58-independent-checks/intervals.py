"""Verify pointwise Fieller coverage and an eight-interval simultaneous sensitivity."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
from gravity import read
from material import calibrate,mechanics
from predict import write

def main():
    p=argparse.ArgumentParser();p.add_argument('experiment',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    d=a.experiment;cfg=json.loads((d/'design.json').read_text())
    chi,se=calibrate(d/'reference.csv',cfg);rows=[]
    obs=read(d/'raw.csv');prior={(r['case'],r['world'],r['resolution']):r for r in read(d/'intervals.csv')}
    family=len(prior);assert family==8
    for c in cfg['cases']:
        act=mechanics(c)['signed_action'];v=act*np.array(cfg['clock_gains'])**2
        for (case,world,res),r in sorted(prior.items()):
            if case!=c['name']:continue
            raw=sorted((t for t in obs if (t['case'],t['world'],t['resolution'])==(case,world,res)),key=lambda t:t['probe'])
            y=np.array([float(t['observed_angle'])-float(t['launch_phase']) for t in raw])
            diag=float(raw[0]['variance']);off=float(raw[0]['covariance'])
            det=diag**2-off**2;S_inv=np.array([[diag,-off],[-off,diag]])/det
            variance=1/(v@S_inv@v);g=variance*(v@S_inv@y)
            def endpoints(z):
                def fun(ratio):return (g-chi*ratio)**2-z*z*(variance+(ratio*se)**2)
                mu=g/chi
                return brentq(fun,0,mu),brentq(fun,mu,3)
            lo,hi=endpoints(norm.ppf(.975))
            assert max(abs(lo-float(r['low95'])),abs(hi-float(r['high95'])))<1e-8
            bl,bh=endpoints(norm.ppf(1-.05/(2*family)))
            truth=1 if world=='shared' else 1.12;other=2.12-truth
            rows.append(dict(case=case,world=world,resolution=res,point_lower=lo,point_upper=hi,
                             simultaneous_lower=bl,simultaneous_upper=bh,
                             point_covers_truth=int(lo<=truth<=hi),simultaneous_covers_truth=int(bl<=truth<=bh),
                             point_excludes_alternative=int(not lo<=other<=hi),
                             simultaneous_excludes_alternative=int(not bl<=other<=bh),family_intervals=family))
    write(a.output,rows)
if __name__=='__main__':main()
