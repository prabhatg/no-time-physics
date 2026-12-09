"""Predict the 144 stage readings using calibrated launch records and independent optical inversion."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def turn(momentum):
    return np.sqrt(1 + momentum ** 2) - 1


def common_double(index, transit):
    # Remove the unknown mixture from every launch, then average three orthogonal projections.
    delta = index[:, 1] - index[:, 0]
    first = index[:, 0]
    normal = first - delta * (first @ delta) / (delta @ delta)
    return float(np.mean(transit @ normal) / (normal @ first))


def well_resolved(index, transit, design):
    se_u = design['timing']['half_transit_sd']
    sd_common = design['calibration']['common_mode_relative_sd']
    sd_ind = design['calibration']['independent_relative_sd']
    changes = []
    for j in range(2):
        for i in [None, 0, 1, 2]:
            shift = np.zeros((3, 2))
            if i is None:
                shift[:, j] = sd_common
            else:
                shift[i, j] = sd_ind
            changes.append((common_double(index/(1-shift),transit)-common_double(index/(1+shift),transit))/2)
    for ii in range(3):
        for kk in range(3):
            du = np.zeros((3,3))
            du[ii,kk] = se_u
            changes.append((common_double(index,transit+du)-common_double(index,transit-du))/2)
    return common_double(index,transit), float(np.linalg.norm(changes))


def bracket(index, transit, design):
    # Separate bands cover both the shared and individual index errors at a four-SD per-cell margin.
    lo, hi = design['medium']['fraction_range']
    bounds = np.array([index @ [1-f, f] for f in (lo,hi)])
    noise = 4 * design['timing']['half_transit_sd']
    cal = 4 * np.hypot(design['calibration']['common_mode_relative_sd'],
                       design['calibration']['independent_relative_sd'])
    minimum = np.min(bounds,axis=0)/(1+cal)
    maximum = np.max(bounds,axis=0)/(1-cal)
    lower = float(np.max((transit-noise)/maximum))
    upper = float(np.min((transit+noise)/minimum))
    if lower > upper:
        raise ValueError('Public fraction and uncertainty bands inconsistent')
    return lower, upper


def freeze(design, records):
    out = {'agent': 'A', 'lane':'PROBE-0004', 'kind':'prospective simulation forecast', 'families':{}}
    diagnostics = {}
    jitter = design['shuttle']['supplied_fractional_offset_halfwidth']/np.sqrt(3)
    for fam, benches in records['families'].items():
        family={}
        for bench, reading in benches.items():
            index = np.asarray(reading['calibrated_group_index'])
            labels = sorted(reading['records'])
            pulse = np.array([sum(reading['records'][l]) for l in labels])
            double = pulse==2
            assert sum(double)==3 and len(labels)==8
            transit = np.array([reading['half_transits'][l] for l in labels])[double]
            momentum = 0.15 + 1.15 * pulse
            lengths = turn(momentum)
            additive = float(turn(2.45))
            lower,upper=bracket(index,transit,design)
            if fam=='W':
                estimate, spread = well_resolved(index,transit,design)
                low_call, high_call = estimate - 4*spread, estimate+4*spread
            else:
                estimate,spread = (lower+upper)/2, (upper-lower)/2
                low_call, high_call = lower,upper
            lengths[double]=estimate
            # T571 fractional impulse and force gains are shared over all commissioned turns.
            # The optical double estimate does not consume either nuisance.
            a = jitter*momentum**2 / np.sqrt(1+momentum**2)
            b = -jitter*lengths
            a[double]=b[double]=0
            c=spread*double.astype(float)
            covariance=np.outer(a,a)+np.outer(b,b)+np.outer(c,c)
            call = 'shorter' if high_call<additive-4*jitter*5 else ('longer' if low_call>additive+4*jitter*5 else 'none')
            family[bench]=dict(labels=labels,span=lengths.tolist(),covariance=covariance.tolist(),additivity_call=call)
            diagnostics[bench]=dict(estimate=estimate,spread=spread,range_with_four_sd_input_bands=[lower,upper],call=call)
        out['families'][fam]=family
    return out,diagnostics


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('design',type=Path);p.add_argument('records',type=Path);p.add_argument('output',type=Path);p.add_argument('diagnostics',type=Path)
    a=p.parse_args()
    assert hashlib.sha256(a.records.read_bytes()).hexdigest()=='efc9d86b412b0e1838f4d4faae5a461de6110130ebeb52b7240c829ef8057434'
    forecast,details=freeze(json.loads(a.design.read_bytes()),json.loads(a.records.read_bytes()))
    encoded=json.dumps(forecast,allow_nan=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
    a.output.write_bytes(encoded)
    a.diagnostics.write_text(json.dumps(details,indent=2)+'\n')
