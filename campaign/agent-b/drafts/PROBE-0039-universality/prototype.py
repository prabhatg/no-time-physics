#!/usr/bin/env python3
"""Agent B · draft prototype (not claimed, not frozen, no count) for a universality decomposition of clock responses.
Log reading of clock m in state s:  y_ms = log tau_s + sum_k A_mk e_ks + noise, where tau_s is the interval the event
record reads (geometry, from counts or fringes as in T627-T629) and e_s are environmental causes (temperature, field,
pressure ...) that clocks feel differently.  The reader sees clock readings and the record interval, never A or e.
Steps:  (1) from training states, the non-universal subspace = principal directions of the log ratios y_m - y_ref;
(2) weights w with sum(w) = 1 and w orthogonal to that subspace give a 'universal clock' u_s = w . y_s;
(3) compare u_s with the record interval log tau_s on held-out states.
Cases: (a) causes clocks feel differently (each with some average share, as any real cause has); (b) a cause with a universal share c (all clocks feel it equally, the record does
not); (c) the universal share alone (T627's shared clock response).  Usage: python3 prototype.py out.json"""
import json, sys
import numpy as np
rng = np.random.default_rng(390039)
M, K, S_TRAIN, S_TEST, NOISE = 6, 3, 60, 20, 2e-5
def world(universal_share=0.0, only_universal=False):
    A = rng.normal(0, 1, (M, K)) * 0.02
    if only_universal: A[:] = 0.0
    A[:, 0] += universal_share                               # cause 0 also has a part every clock feels equally
    e = rng.normal(0, 1, (S_TRAIN + S_TEST, K)); tau = np.exp(rng.uniform(-0.3, 0.3, S_TRAIN + S_TEST))
    y = np.log(tau)[:, None] + e @ A.T + rng.normal(0, NOISE, (S_TRAIN + S_TEST, M))
    return y, np.log(tau)
def universal_weights(y_train, k):
    R = y_train[:, 1:] - y_train[:, :1]                      # log ratios against clock 0: free of tau
    R = R - R.mean(0); U, s, Vt = np.linalg.svd(R, full_matrices=False)
    B = np.vstack([np.zeros(k), Vt[:k].T])                    # non-universal directions in clock space, defined up to the 1 direction
    B = B - B.mean(0)                                         # remove any component along the all-ones vector
    # weights w: sum w = 1, w . B = 0, minimum norm
    C = np.vstack([np.ones(M), B.T]); rhs = np.zeros(1 + k); rhs[0] = 1
    return np.linalg.lstsq(C, rhs, rcond=None)[0], s
out = {}
for name, kw in (("a: causes clocks feel differently (each with some average share)", {}), ("b: cause 0 with a universal share 0.01", dict(universal_share=0.01)),
                 ("c: universal share only (T627 shared clock response)", dict(universal_share=0.01, only_universal=True))):
    y, lt = world(**kw); w, s = universal_weights(y[:S_TRAIN], K)
    # w . y = log tau + (mean sensitivity) . e : the universal share is not separable from tau by clocks alone (T624).
    # With the record interval on training states, regress the remainder on the ratio coordinates (which carry e up to a
    # linear map) and correct held-out states; a remainder outside that span is a cause every clock feels equally.
    z = y[:, 1:] - y[:, :1]; Z = np.column_stack([np.ones(len(z)), z])
    beta = np.linalg.lstsq(Z[:S_TRAIN], y[:S_TRAIN] @ w - lt[:S_TRAIN], rcond=None)[0]
    u_raw = y[S_TRAIN:] @ w; u = u_raw - Z[S_TRAIN:] @ beta
    resid_raw = u_raw - lt[S_TRAIN:]; resid = u - lt[S_TRAIN:]
    out[name] = dict(singular_values_of_log_ratios=[float(x) for x in s[:K + 1]], weights=[float(x) for x in w],
                     clocks_only_combination_minus_record_spread=float(np.std(resid_raw)),
                     corrected_combination_minus_record_spread=float(np.std(resid)),
                     reading="the corrected clock combination tracks the record interval on held-out states" if np.std(resid) < 1e-4 else "a remainder no clock ratio carries: every clock moved together while the record did not")
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
