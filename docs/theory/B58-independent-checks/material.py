"""Propagate the two finite masses in their laboratory coordinates using matrix exponentials."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from predict import write

def mechanics(config):
    m,M,k,K=(config[v] for v in ('m','M','k','K'))
    # Components x, X, v, V, accumulated action, constant 1.
    v=np.array([0.,0.,0.,0.,0.,1.])
    work=0
    for h,f in config['pulses']:
        mat=np.zeros((6,6))
        mat[0,2]=mat[1,3]=1
        mat[2]=[-k/m,k/m,0,0,0,f/m]
        mat[3]=[k/M,-(K+k)/M,0,0,0,-f/M]
        mat[4]=[f/2,-f/2,0,0,0,0]
        old=v[0]-v[1];v=expm(h*mat)@v
        work+=f*(v[0]-v[1]-old)
    x,X,u,U,action,_=v
    energy=.5*(m*u*u+M*U*U+k*(x-X)**2+K*X**2)
    assert abs(work-energy)<1e-12
    return dict(signed_action=action,work=work,energy=energy,endpoint_x=x,endpoint_support=X,
                velocity_x=u,velocity_support=U)

def calibrate(ref,cfg):
    grouped=defaultdict(dict)
    with ref.open() as stream:
        for r in csv.DictReader(stream):
            z=(float(r['end_force'])+float(r['start_force']))/2*(float(r['end_mark'])-float(r['start_mark']))*float(r['dwell'])
            grouped[r['block']][int(r['sign'])]=(z,float(r['interferometric_phase_rad']))
    x=[];y=[]
    for v in grouped.values():
        x.append(v[1][0]-v[-1][0]);y.append(v[1][1]-v[-1][1])
    S=sum(v*v for v in x)
    chi=sum(i*j for i,j in zip(x,y))/S
    sigma=math.hypot(math.sqrt(2)*cfg['phase_noise']/math.sqrt(S),chi*cfg['ruler_fractional_sigma'])
    return chi,sigma

def main():
    p=argparse.ArgumentParser();p.add_argument('config',type=Path);p.add_argument('output',type=Path);p.add_argument('--reference',type=Path);args=p.parse_args()
    design=json.loads(args.config.read_text())
    rows=[]
    for c in design['cases']:
        rec=dict(case=c['name'],**mechanics(c))
        if args.reference:
            chi,sigma=calibrate(args.reference,design)
            rec.update(action_calibration=chi,calibration_sigma=sigma,phase_rad=chi*rec['signed_action'])
        rows.append(rec)
    write(args.output,rows)

if __name__=='__main__':main()
