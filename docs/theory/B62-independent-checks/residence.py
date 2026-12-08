"""Predict bounded residence ambiguity and check finite-lattice extrema independently."""
import argparse
import csv
import itertools
import json
import math
from pathlib import Path

def write(path,rows):
    with Path(path).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def read(path):
    with Path(path).open() as f:return list(csv.DictReader(f))

def field(k,f,q):
    energy=q*k
    return (1-f)*(energy*math.sqrt(1-2*.145/12)+energy**2/24)/24**2

def direct_laser(start,end,g):
    def x(t):
        return g*(max(0,t-start)**2-max(0,t-end)**2)/2
    return 256*(x(64)-2*x(32)+x(0))

def main():
    p=argparse.ArgumentParser();p.add_argument('calibration',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    fit=json.loads(a.calibration.read_text())['fit']
    cases=[('low',fit['kappa_bounds'][0],fit['trap_bounds'][1]),('nominal',fit['kappa'],fit['trap_fraction']),('high',fit['kappa_bounds'][1],fit['trap_bounds'][0])]
    rows=[]
    for h,q in itertools.product((4,8,16),(1,2)):
        for label,k,f in cases:
            g=field(k,f,q);d=h/2;eps=h/1024
            a0=8+eps;a1=8+h-d-eps
            early=direct_laser(a0,a0+d,g);late=direct_laser(a1,a1+d,g)
            for t,v in [(a0,early),(a1,late)]:
                assert abs(256*g*(t*d+d*d/2)-v)<3e-13
            rng=256*g*d*(h-d);grid=12
            vals=[]
            for occupied in itertools.combinations(range(grid),grid//2):
                v=sum(direct_laser(8+j*h/grid,8+(j+1)*h/grid,g) for j in occupied)
                vals.append(v)
            assert abs(max(vals)-min(vals)-rng)<5e-13
            rows.append(dict(width=h,quanta=q,gain=label,absolute_field=g,outward=q,inward=q,gross=2*q,final_net=0,
                             clock_exposure_over_T=g*d/32,early_phase=early,late_phase=late,
                             two_history_floor=(late-early)/2,phase_separation_over_001=(late-early)/.01,
                             two_history_floor_above_001=int(late-early>.02),sharp_floor=rng/2,
                             finite_grid_profiles=len(vals),grid_phase_range=max(vals)-min(vals)))
    write(a.output,rows)
if __name__=='__main__':main()
