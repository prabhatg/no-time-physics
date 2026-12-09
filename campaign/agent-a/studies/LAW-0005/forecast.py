"""Closed integrals for the signed Michel analyzer and full accepted yield."""
import json
from pathlib import Path

import numpy as np


def prediction(cal, design, rival):
    a, b = cal['angle1'], cal['angle2']
    x = cal['energy_cut']
    signed_analyzing_weight = 1/6 - (x**4/2 - x**3/3)
    accepted_weight = 1 - 2*x**3 + x**4
    gate = np.exp(-design['gate_open']/cal['lifetime']) - np.exp(-design['gate_close']/cal['lifetime'])
    rows = {}
    for case in design['settings']:
        if case == 'no-pulse':
            projection = 1
        else:
            pairing = {'paired': 1, 'inverted': -1, 'fresh': 0}[case]
            correlation = 0 if rival else pairing * (2*cal['fidelity']-1)
            projection = np.cos(a)*np.cos(b) + correlation*np.sin(a)*np.sin(b)
        ideal = cal['polarization'] * gate * signed_analyzing_weight * projection
        rows[case] = dict(ideal_signed=float(ideal),
                          detected_signed=float(ideal*cal['efficiency']*(1-2*cal['hemisphere_error'])),
                          detected_total=float(accepted_weight*gate*cal['efficiency']))
    return rows


def vector(rows, cases):
    return np.array([[rows[k]['detected_signed'], rows[k]['detected_total']] for k in cases]).ravel()


def main():
    cfg = json.loads(Path('settings.json').read_text())
    frozen = json.loads(Path('calibrations.json').read_text())
    pars = {name: row['value'] for name, row in frozen.items()}
    cases = cfg['settings']
    out = {'ordering': [[case, col] for case in cases for col in ('detected_signed','detected_total')]}
    for label in ('paired-record', 'fresh-record'):
        rival = label == 'fresh-record'
        means = prediction(pars, cfg, rival)
        j = np.zeros((2*len(cases), len(pars)))
        for i, name in enumerate(pars):
            step = 1e-6
            hi, lo = dict(pars), dict(pars)
            hi[name] += step
            lo[name] -= step
            j[:, i] = (vector(prediction(hi, cfg, rival), cases) - vector(prediction(lo, cfg, rival), cases))/(2*step)
        cov_cal = j @ np.diag([v['se']**2 for v in frozen.values()]) @ j.T
        cov = cov_cal.copy()
        for i, case in enumerate(cases):
            signed, total = [means[case][k] for k in ('detected_signed','detected_total')]
            c = signed*(1-total)
            block = np.array([[total-signed**2,c],[c,total*(1-total)]]) / cfg['issues_per_setting']
            cov[2*i:2*i+2,2*i:2*i+2] += block
        out[label] = dict(means=means, covariance=cov.tolist(), shared_calibration_covariance=cov_cal.tolist())
    Path('forecasts.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
