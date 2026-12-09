"""Prospective Agent A peer calculation for PROBE-0009 using public calibration only."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import least_squares
from scipy.special import j0, ndtr, softmax


G = 9.80665
PERIOD = np.sqrt(8 * .060 / G)
GYRO_GRADIENT = 1.83247e8 * .76077e-6
POINTERS = ('second', 'fifth', 'sixth')
TRITS = ('early', 'late', 'missing')
STATES = tuple(a + suffix for a in 'ABC' for suffix in ('', '-swapped'))
TRIPLES = list(itertools.product(range(3), repeat=3))
CELLS = ['_'.join(TRITS[i] for i in t) for t in TRIPLES]
SUCCESS = [CELLS.index(s) for s in ('late_late_late', 'early_late_late', 'late_early_late',
                                    'early_early_late', 'late_early_early', 'early_early_early')]
LABELS = ['p_'+CELLS[i] for i in SUCCESS] + ['spin_'+CELLS[i] for i in SUCCESS]
N_MAIN, N_CONTROL = 200000, 30000
STANDARDS = {'apex': (1, .0004), 'gradient': (1, .003), 'freq': (1, .00003),
             'angle': (0, .003), 'vis': (.90, .004), 'spin_eff': (.98, .001)}
for p in POINTERS:
    for key, center, sd in [('eff', .970, .0012), ('zero', 0, .00025),
                            ('noise', .01055, .00030), ('coherence', .994, .001)]:
        STANDARDS[p+'_'+key] = center, sd
NSTD = len(STANDARDS)
DURATION = np.full((6, 8), .88)
DURATION[:, [0, 7]] = 1
for i in range(6):
    DURATION[i, [1 + i % 2, 3, 4 + i // 2]] = 1.12
NODES, GW = hermgauss(9)
GW = GW / np.sqrt(np.pi)
# Each row contains the six indicators published for each pure cohort.
PURE_FEATURES = np.array([[int(t[i] == k) for i in range(3) for k in (1, 2)]
                          for t in TRIPLES])
SINGLE_FEATURES = np.eye(3)[:, 1:]
LINKED_FEATURES = np.eye(27)[:, 1:]


def apparatus(x):
    s = {k: m + sd*x[i] for i, (k, (m, sd)) in enumerate(STANDARDS.items())}
    w = softmax(np.r_[x[NSTD:], 0.])
    period = PERIOD*np.sqrt(s['apex'])*(1 + 1e-4*np.sqrt(2)*NODES)
    d = DURATION[:, None, :] * period[None, :, None]
    ends = d.cumsum(axis=-1)
    trits = []
    for i, cutoff, p in zip((1, 4, 5), (2., 5.12, 6.), POINTERS):
        early = ndtr((cutoff*PERIOD - ends[:, :, i] - s[p+'_zero']) / s[p+'_noise'])
        eff = s[p+'_eff']
        trits.append(np.stack([eff*early, eff*(1-early), np.full_like(early, 1-eff)], axis=-1))
    joint = np.einsum('rni,rnj,rnk->rnijk', *trits).reshape(6, len(GW), 27)
    return s, w, d, ends, joint


def spin(d, ends, harmonic, s):
    if harmonic == 0:
        return np.ones(d.shape[:2])
    omega = 2*np.pi*harmonic/PERIOD*s['freq']
    half = omega*d/2
    arc = (2*G/omega**3)*(np.sin(half)-half*np.cos(half))
    integral = (arc*np.exp(1j*omega*(ends-d/2))).sum(axis=-1)
    return j0(GYRO_GRADIENT*s['gradient']*abs(integral))


def contrast(s, with_pointers):
    a = s['vis']*s['spin_eff']*np.cos(s['angle'])
    if with_pointers:
        a *= np.prod([s[p+'_coherence'] for p in POINTERS])
    return a


def blocks(x, data):
    s, w, _, _, joint = apparatus(x)
    by_state = np.einsum('n,rnc->rc', GW, joint)
    mix = w@by_state
    for i, state in enumerate(STATES):
        rows = [data['pointer_calibration'][p][state] for p in POINTERS]
        n = rows[0]['issued']
        assert all(row['issued'] == n for row in rows)
        obs = [row[l] for row in rows for l in ('late','missing')]
        yield by_state[i], PURE_FEATURES, np.asarray(obs)/n, n
    for j, p in enumerate(POINTERS):
        row = data['source_'+p+'_only']
        n = row['issued']
        marginal = mix.reshape(3,3,3).sum(axis=tuple(k for k in range(3) if k!=j))
        yield marginal, SINGLE_FEATURES, np.array([row['late'],row['missing']])/n, n
    row = data['source_linked']
    n = row['issued']
    yield mix, LINKED_FEATURES, np.array([row['cells'][c] for c in CELLS[1:]])/n, n
    for ptr in (False, True):
        row = data['analyzer_coil_off_x_' + ('with_pointers' if ptr else 'no_pointers')]
        n = row['issued']
        a = contrast(s, ptr)
        pm = [(s['spin_eff'] + a)/2, (s['spin_eff'] - a)/2, 1-s['spin_eff']]
        yield np.array(pm), SINGLE_FEATURES, np.array([row['minus'],row['missing']])/n, n


def whiteners(x, data):
    result = []
    for pm, design, _, n in blocks(x, data):
        center = design - pm @ design
        cov = center.T @ (pm[:, None]*center)
        result.append(np.linalg.inv(np.linalg.cholesky(cov/n)))
    return result


def residual(x, data, transforms):
    parts = [x[:NSTD]]
    for transform, (pm, design, obs, _) in zip(transforms, blocks(x, data)):
        parts.append(transform @ (pm@design-obs))
    return np.concatenate(parts)


def vector_and_sampling(x):
    s,w,d,ends,joint = apparatus(x)
    selected = joint[:,:,SUCCESS]
    prob = np.einsum('r,n,rnk->k',w,GW,selected)
    signed = contrast(s, True)*np.einsum('r,n,rnk,rn->k',w,GW,selected,spin(d,ends,1,s))
    control = contrast(s, True)*np.array([1.,np.einsum('r,n,rn->',w,GW,spin(d,ends,2,s))])
    mean = np.r_[prob, signed]
    moment = np.block([[np.diag(prob),np.diag(signed)],
                       [np.diag(signed),np.diag(prob*s['spin_eff'])]])
    cov = np.zeros((14,14))
    cov[:12,:12] = (moment-np.outer(mean,mean))/N_MAIN
    cov[12:,12:] = np.diag((s['spin_eff']-control**2)/N_CONTROL)
    return np.r_[mean, control], cov


def jacobian(fn, x, step=2e-5):
    dx = np.eye(len(x))*step
    return np.array([(fn(x+h)-fn(x-h))/(2*step) for h in dx]).T


def make(data, cal_sha):
    x = np.r_[np.zeros(NSTD), np.log(np.array([.20,.07,.27,.03,.20])/.23)]
    for _ in range(10):
        transforms = whiteners(x, data)
        fit = least_squares(residual, x, args=(data,transforms), xtol=1e-12, ftol=1e-12, gtol=1e-12)
        if not fit.success:
            raise ValueError(fit.message)
        change = np.max(abs(fit.x-x))
        x=fit.x
        if change < 2e-7:
            break
    else:
        raise ValueError('calibration whitening failed to converge')
    transforms = whiteners(x,data)
    jac = jacobian(lambda z:residual(z,data,transforms),x)
    post = np.linalg.inv(jac.T@jac)
    m,sampling = vector_and_sampling(x)
    jac = jacobian(lambda z:vector_and_sampling(z)[0],x)
    shared = jac @ post @ jac.T
    total = shared+sampling
    s,w,d,ends,_ = apparatus(x)
    order_fraction = w.reshape(3,2)[:,1]/w.reshape(3,2).sum(axis=1)
    if not np.all((order_fraction > 0) & (order_fraction < .6)):
        raise ValueError('state fit outside physical swap range')
    np.linalg.cholesky(total)
    result = dict(labels=LABELS, mean=m[:12].tolist(), cov=total[:12,:12].tolist())
    details = dict(study='PROBE-0009', commissioning_sha256=cal_sha, total_issued_forecast=260000,
                   route_order=STATES, input_standards={k:list(v) for k,v in STANDARDS.items()},
                   route_order_prob=w.tolist(), route_swap_fraction_ABC=order_fraction.tolist(),
                   fit_standard_z=x[:NSTD].tolist(), fit_log_weights_relative_last=x[NSTD:].tolist(),
                   fit_covariance=post.tolist(), calibration_residual_chisq=float(np.dot(residual(x,data,transforms),residual(x,data,transforms))),
                   standard_and_weight_rank=int(np.linalg.matrix_rank(post)), control_labels=['coil_off_x','second_harmonic_x'],
                   control_mean=m[12:].tolist(), control_predictive_sd=np.sqrt(np.diag(total))[12:].tolist(),
                   primary_minimum_correlation_eigenvalue=float(np.linalg.eigvalsh(total[:12,:12]/np.outer(np.sqrt(np.diag(total))[:12],np.sqrt(np.diag(total))[:12])).min()),
                   sampling_cov_14=sampling.tolist(), shared_cov_14=shared.tolist())
    return result,details


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('commissioning',type=Path)
    p.add_argument('forecast',type=Path)
    p.add_argument('diagnostics',type=Path)
    a=p.parse_args()
    content=a.commissioning.read_bytes()
    results=make(json.loads(content),hashlib.sha256(content).hexdigest())
    for path,obj in zip((a.forecast,a.diagnostics),results):
        path.write_text(json.dumps(obj,indent=1,allow_nan=False)+'\n')
