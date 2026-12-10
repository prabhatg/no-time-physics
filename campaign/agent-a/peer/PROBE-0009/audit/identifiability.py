"""Public response-rank check for single vs paired timing cohorts in PROBE-0009."""
import argparse
import itertools
import json
from pathlib import Path
import numpy as np
from calibration_check import POINTERS, TRITS, STATES, solve


def audit(cal):
    pure=cal['pointer_calibration']
    response={}
    for state in STATES:
        for p in POINTERS:
            group=[r for r in pure[p].values() if r['ideal']==pure[p][state]['ideal']]
            counts=np.array([sum(r[x] for r in group) for x in TRITS],dtype=float)
            response[state,p]=counts/counts.sum()
    def matrix(subsets):
        rows=[np.ones(6)]
        for subset in subsets:
            for outcome in itertools.product(range(3),repeat=len(subset)):
                rows.append([np.prod([response[state,p][i] for i,p in zip(outcome,subset)]) for state in STATES])
        return np.asarray(rows)
    singles=matrix([(p,) for p in POINTERS])
    pairs=matrix([('second','fifth'),('second','sixth')])
    weights=np.array(solve(cal)['fitted_order_weights'])
    # Shift 0.01 of total source mass towards swapped in A and away from swapped in B.
    displacement=np.array([-.01,.01,.01,-.01,0,0])
    alt=weights+displacement
    assert min(alt)>0 and np.max(alt[1::2]/(alt[::2]+alt[1::2]))<.6
    d1=float(np.max(np.abs(singles@displacement)))
    d2=float(np.max(np.abs(pairs@displacement)))
    assert np.linalg.matrix_rank(singles,tol=1.e-12)==4 and d1<1.e-14
    assert np.linalg.matrix_rank(pairs,tol=1.e-12)==6 and d2>.005
    return dict(state_order=STATES, single_response_rank=4, pair_response_rank=6,
                pair_singular_values=np.linalg.svd(pairs,compute_uv=False).tolist(),
                reference_state_weights=weights.tolist(),alternative_state_weights=alt.tolist(),
                max_single_probability_change=d1, max_pair_probability_change=d2,
                status='Calibration-only analytic sensitivity under the pooled independent response model; no held record used.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('public_calibration',type=Path)
    a=p.parse_args()
    print(json.dumps(audit(json.loads(a.public_calibration.read_bytes())),indent=2))
