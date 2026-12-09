"""Check six public calibration forecasts without importing the issuer's software."""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import j0


POINTERS = ('second', 'fifth', 'sixth')
TRITS = ('early', 'late', 'missing')
ALL_CELLS = list(itertools.product(TRITS, repeat=3))
STATES = [route + order for route in 'ABC' for order in ('', '-swapped')]
PERIOD = (8*.060/9.80665)**.5


def spin_factor(route_name, harmonic):
    # Direct quadrature in local flight coordinates. A random initial drive phase
    # averages analyzer X to J0(abs(complex first-harmonic amplitude)).
    durations = np.full(8, .88)
    durations[[0, 7]] = 1.
    durations[[1, 3, 4 + 'ABC'.index(route_name[0])]] = 1.12
    if route_name.endswith('-swapped'):
        durations[[1, 2]] = durations[[2, 1]]
    omega = 2*np.pi*harmonic/PERIOD
    starts = np.r_[0., np.cumsum(durations)[:-1]]*PERIOD
    def projection(fn):
        return sum(quad(lambda s: (9.80665/2)*s*(d-s)*fn(omega*(start+s)),
                        0, d, epsabs=1.e-14)[0] for start, d in zip(starts, durations*PERIOD))
    return j0(1.83247e8*.76077e-6*np.hypot(projection(np.cos), projection(np.sin)))


def solve(cal):
    n = np.array([cal['source_linked']['cells']['_'.join(cell)] for cell in ALL_CELLS])
    assert n.sum() == cal['source_linked']['issued']
    ptr = cal['pointer_calibration']
    M = np.empty((27, 6))
    targets = []
    for i, state in enumerate(STATES):
        ideal = tuple(ptr[p][state]['ideal'] for p in POINTERS)
        targets.append(ALL_CELLS.index(ideal))
        class_response = []
        for p, tag in zip(POINTERS, ideal):
            pooled = [row for row in ptr[p].values() if row['ideal'] == tag]
            totals = np.array([sum(z[t] for z in pooled) for t in TRITS])
            class_response.append(totals/totals.sum())
        for j, cell in enumerate(ALL_CELLS):
            M[j,i] = np.prod([pr[TRITS.index(v)] for pr,v in zip(class_response,cell)])
    # EM updates preserve column normalisation and positivity; no branching constraints.
    w = np.repeat(1/6, 6)
    for i in range(300):
        u = w*(M.T@(n/(M@w)))/n.sum()
        if np.max(np.abs(u-w)) < 1.e-14:
            w = u
            break
        w = u
    spin = cal['analyzer_coil_off_x_with_pointers']
    x0 = (spin['plus'] - spin['minus'])/spin['issued']
    S = np.array([spin_factor(state, 1) for state in STATES]) * x0
    # Comparison of route occupancy without linking the second pointer.
    raw_q=[]
    for p in POINTERS:
        calp=cal[f'source_{p}_only']
        rows=ptr[p]
        def early_response(v):
            pp=[r for r in rows.values() if r['ideal']==v]
            return sum(r['early'] for r in pp)/sum(r['issued'] for r in pp)
        lo,hi=early_response('late'),early_response('early')
        raw_q.append((calp['early']/calp['issued']-lo)/(hi-lo))
    q,early5,weight_c=raw_q
    wr=np.array([1-early5,early5-weight_c,weight_c])
    sep=np.outer(wr,[1-q,q]).ravel()
    prob=(M@w)[targets]
    signed=(M@(w*S))[targets]
    return dict(states=STATES, issued=200000, cells=['_'.join(ALL_CELLS[t]) for t in targets],
                fitted_order_weights=w.tolist(), measured_overall_q=q,
                route_swap=(w.reshape(3,2)[:,1]/w.reshape(3,2).sum(axis=1)).tolist(),
                shared_coil_off=x0, attainable_freq=prob.tolist(), signed_per_issue=signed.tolist(),
                conditional_signed=(signed/prob).tolist(),
                separate_prediction=(M@sep)[targets].tolist(),
                max_separate_linked_gap=float(np.max(np.abs((M@(sep-w))[targets]))))


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('public_calibration',type=Path)
    args=parser.parse_args()
    print(json.dumps(solve(json.loads(args.public_calibration.read_bytes())),indent=2))
