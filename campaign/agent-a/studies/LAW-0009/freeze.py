"""Calibrate independent instruments, then predict the Wilson-loop port algebraically."""
import json
from pathlib import Path
import numpy as np


def calibration(cfg):
    rng = np.random.Generator(np.random.PCG64(cfg['calibration_seed']))
    n = cfg['calibration_issues']
    pars = cfg['truth']
    control = {}
    for name in ('opposite_fidelity','efficiency','mislabel','visibility'):
        # Visibility is the mean of an independent ±1 path reference with calibrated detection.
        p = (1+pars[name])/2 if name=='visibility' else pars[name]
        n_good = int(rng.binomial(n,p))
        est = n_good/n
        se = np.sqrt(est*(1-est)/n)
        control[name] = {'value': 2*est-1 if name=='visibility' else est,
                         'se': float(2*se if name=='visibility' else se),
                         'successes': n_good, 'issues': n}
    a = rng.normal(pars['angle'],0.008,100)
    control['angle'] = {'value': float(a.mean()), 'se': float(a.std(ddof=1)/10),
                        'sum': float(a.sum()), 'squared_sum': float(a@a), 'n': len(a)}
    return control


def prediction(cases, p, fresh_rival):
    output=[]
    for case in cases:
        # A sign ±1 in the center of SU(3) has real fundamental character −1/2.
        if case=='center-free':
            w = 1.
        elif case=='single-loop':
            w = -0.5*(1+2*np.cos(p['angle']))/3
        else:
            f = {'anticorrelated':p['opposite_fidelity'],
                 'persistent':1-p['opposite_fidelity'], 'fresh':0.5}[case]
            if fresh_rival:
                f = 0.5
            w = 1.5*f-0.5
        ideal = (1-w)/2
        observed = p['efficiency']*(1-(1-2*p['mislabel'])*p['visibility']*w)/2
        adj = (((1+2*np.cos(p['angle']))**2-1)/8) if case=='single-loop' else 1.
        adj_dark = p['efficiency']*(1-(1-2*p['mislabel'])*p['visibility']*adj)/2
        output.append([float(w),float(ideal),float(observed),float(adj),float(adj_dark)])
    return output


def main():
    cfg=json.loads(Path('settings.json').read_text())
    c=calibration(cfg)
    p={key:val['value'] for key,val in c.items()}
    cases=cfg['cases']
    out={'cases':cases,'columns':['real_W','ideal_dark','fund_detected_dark','adj_real_W','adj_detected_dark']}
    for label, rival in [('memory',False),('fresh',True)]:
        vals=prediction(cases,p,rival)
        y=np.array(vals)[:,[2,4]].ravel()
        j=np.zeros((2*len(cases),len(p)))
        for i,param in enumerate(p):
            hi,lo=p.copy(),p.copy()
            hi[param]+=1e-6
            lo[param]-=1e-6
            j[:,i]=(np.array(prediction(cases,hi,rival))[:,[2,4]]-np.array(prediction(cases,lo,rival))[:,[2,4]]).ravel()/2e-6
        shared=j @ np.diag([v['se']**2 for v in c.values()]) @ j.T
        total=shared+np.diag(y*(1-y)/cfg['issues'])
        out[label]={'rows':vals,'shared_calibration_covariance':shared.tolist(),
                    'total_covariance':total.tolist()}
    Path('calibrations.json').write_text(json.dumps(c,indent=2)+'\n')
    Path('forecasts.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
