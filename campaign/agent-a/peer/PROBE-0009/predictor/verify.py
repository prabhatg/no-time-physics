"""Independent quadrature, spin-event moments and calibration checks on a prospective forecast."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.stats import chi2

import predict


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('forecast', type=Path)
    p.add_argument('diagnostics', type=Path)
    p.add_argument('commissioning', type=Path)
    a = p.parse_args()
    f = json.loads(a.forecast.read_bytes())
    g = json.loads(a.diagnostics.read_bytes())
    data = json.loads(a.commissioning.read_bytes())
    assert hashlib.sha256(a.commissioning.read_bytes()).hexdigest() == g['commissioning_sha256']
    x = np.r_[g['fit_standard_z'],g['fit_log_weights_relative_last']]
    s,w,d,ends,joint = predict.apparatus(x)
    assert np.allclose(joint.sum(axis=-1), 1)
    worst = 0
    phases = np.arange(192)*2*np.pi/192
    for n in (1,2):
        omega = 2*np.pi*n*s['freq']/predict.PERIOD
        expected = predict.spin(d,ends,n,s)[:,4]
        for k in range(6):
            durations = d[k,4]
            start=0
            components=np.zeros(2)
            for duration in durations:
                def kernel(u):
                    return predict.G*u*(duration-u)/2
                for j, trig in enumerate((np.cos,np.sin)):
                    components[j] += quad(lambda u:kernel(u)*trig(omega*(start+u)),0,duration,epsabs=1e-15)[0]
                start += duration
            phase = predict.GYRO_GRADIENT*s['gradient']*(components[0]*np.cos(phases)-components[1]*np.sin(phases))
            worst = max(worst, abs(np.cos(phase).mean()-expected[k]))
    assert worst < 1e-12
    m=np.array(f['mean'])
    event=np.array(g['sampling_cov_14'])
    shared=np.array(g['shared_cov_14'])
    cov=np.array(f['cov'])
    assert f['labels']==predict.LABELS and np.allclose(cov,(event+shared)[:12,:12],rtol=1e-12,atol=1e-22)
    # Enumerate primary (+1,0,-1) records per selected cell, plus their common complement.
    p,y=m[:6],m[6:]
    weights=[]; samples=[]
    for j in range(6):
        for signed,prob in [(1,(p[j]*s['spin_eff']+y[j])/2),(0,p[j]*(1-s['spin_eff'])),(-1,(p[j]*s['spin_eff']-y[j])/2)]:
            weights.append(prob)
            row=np.zeros(12); row[j]=1; row[6+j]=signed
            samples.append(row)
    samples.append(np.zeros(12)); weights.append(1-p.sum())
    a0=np.asarray(samples)-m
    recovered=a0.T@(np.asarray(weights)[:,None]*a0)/200000
    assert min(weights)>0 and np.max(abs(recovered-event[:12,:12])) < 1e-19
    dof=18+6*6+3*2+26+2*2-len(x)
    print(json.dumps(dict(max_phase_validation_error=float(worst),max_issued_covariance_error=float(abs(recovered-event[:12,:12]).max()),
                          minimum_correlation_eigenvalue=g['primary_minimum_correlation_eigenvalue'],
                          calibration_residual_degrees_of_freedom=dof,
                          nominal_linear_gaussian_calibration_tail=float(chi2.sf(g['calibration_residual_chisq'],dof)),
                          signed_abs_less_than_cell_probability=bool(np.all(abs(y)<=p)),
                          represented_event_fraction=float(p.sum()),
                          conditional_spins_per_linked_cell=(y/p).tolist()),indent=2))
