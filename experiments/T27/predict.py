"""Fit two separate rest specimens and freeze predictions from the unclocked packet alone."""
import os
for v in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[v]='1'
import argparse
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from common import CASES,quad,mask,write,sha
from lattice import fields


def reset():
    truth_spin=2/3;truth_capture=5/4
    init=np.ones(2,complex)/np.sqrt(2)
    def resting(t):
        q=expm(-1j*np.diag([truth_spin/2,-truth_spin/2])*t)@init
        f=2*q[0]*q[1].conj()
        probs=expm(np.array([[-truth_capture,0.],[truth_capture,0.]])*t)@np.array([1.,0.])
        return f,probs
    f,p=resting(.25)
    gamma=-np.angle(f)/.25;eta=-np.log(p[0])/.25
    out=[]
    for t in (.25,0.,.5,1.):
        f,p=resting(t)
        out.append(dict(probe='spin',time=t,fit_rate=gamma,obs_re=f.real,obs_im=f.imag,
                        prediction_error=abs(f-np.exp(-1j*gamma*t))))
        out.append(dict(probe='capture',time=t,fit_rate=eta,obs_re=p[1],obs_im=0.,
                        prediction_error=abs(p[1]-(1-np.exp(-eta*t)))))
    return out


def unclocked(c,n):
    k,w=quad(c,n);(r,t,psi),(dr,dt)=fields(c,k,derivative=True)
    pt=np.dot(w,abs(t)**2);pr=np.dot(w,abs(r)**2)
    tau=w@(np.sum(abs(psi)**2*mask(c),axis=1)/(2*np.sin(k)))
    ht=-w@(dt*t.conj()).imag;hr=-w@(dr*r.conj()).imag
    return dict(PT=pt,PR=pr,dwell=tau,raw_T=ht,raw_R=hr,
                cond_T=ht/pt if pt>1e-6 else '',cond_R=hr/pr if pr>1e-6 else '')


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    write(out/'calibration.csv',reset())
    forecasts=[];checks=[]
    for c in CASES:
        high=unclocked(c,192);low=unclocked(c,96)
        forecasts.append(dict(case=c.name,k_center=c.center,half_width=c.width,**high))
        checks.append(dict(case=c.name,weight_error=abs(quad(c,192)[1].sum()-1),
                           field_and_port_identity=abs(high['raw_T']+high['raw_R']-high['dwell']),
                           baseline_flux_error=abs(high['PT']+high['PR']-1),
                           quadrature_error=max(abs(v-low[key]) for key,v in high.items() if v!='')))
    write(out/'predictions.csv',forecasts);write(out/'prediction_checks.csv',checks)
    files=['calibration.csv','predictions.csv','prediction_checks.csv']
    manifest=out/'prediction_lock.sha256'
    manifest.write_text(''.join(f'{sha(out/name)}  {name}\n' for name in files))
    print(f'Unclocked seven-packet forecast lock: {sha(manifest)}')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
