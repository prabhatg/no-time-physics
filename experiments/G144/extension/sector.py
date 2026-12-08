"""Flat FLRW propagation after a local recoil. Scale factor is prescribed."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import write_rows
import numpy as np
from scipy.integrate import solve_ivp
from actuator import trial,kick
def run():
    rows=[]
    for M in [2.,8.]:
        d=trial(M=M);q=kick(.6);doppler=(np.hypot(M,q)+q)/M
        for b in [.2,1.]:
            for law in ['linear','exponential']:
                a=(lambda t:1+b*t) if law=='linear' else (lambda t:(1+b)**t)
                chi=solve_ivp(lambda t,y:[1/a(t)],(0,1),[0.],rtol=2e-12,atol=2e-14).y[0,-1]
                pred=np.log1p(b)/b if law=='linear' else (1-1/(1+b))/np.log1p(b)
                assert abs(chi-pred)<1e-10
                rows.append(dict(M=M,end_scale=1+b,history=law,recoil_stretch=doppler,
                    observed_period_ratio=doppler*a(1)/a(0),comoving_distance=chi,
                    reception_proper_distance=a(1)*chi,mechanical_miss=d['miss'],
                    external_work=d['external_work'],clock_reunion_error=d['reunion_error']))
    return rows

if __name__=='__main__':
    write_rows(sys.argv[1],run())
