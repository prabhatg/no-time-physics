#!/usr/bin/env python3
"""PROBE-0037 · size check of the consistency test before the freeze (not scored).
Usage: python3 rehearsal/null_check.py <out.json>
Draws gates under the shared-gain, homogeneous law (with the frozen exposures, gain and scale drawn as in the design) and
records how often the exact conditional p-value falls below 0.05, 0.01 and 0.001: (a) at the true exposures, the exact
test, which should not exceed the nominal rate; (b) with exposures estimated from a fresh 24-diamond calibration and the
frozen 27-point maximum, which should be at or below it.  Also a power check at the frozen per-gate level 0.00025
for the smallest registered departures (volume factor 0.9; beta = 0.55)."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evaluator"))
from consistency import p_value, calibration_corners
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "design.json"))); B = D["parameters"]["reference_counts"]
rng = np.random.default_rng(370037)
def gate(g, a, hV=1.0, A2=None):
    A2 = a * a if A2 is None else A2
    return int(rng.poisson(g * B["Z"])), int(rng.poisson(g * B["L"] * a)), int(rng.poisson(g * hV * B["V"] * A2))
res = {}
b = (B["Z"], B["L"], B["V"]); ps = []
for _ in range(1500):
    nz, nl, nv = gate(rng.uniform(0.75, 0.92), rng.uniform(0.7, 1.4)); ps.append(p_value(nz, nl, nv, b))
ps = np.array(ps); res["true_exposures"] = {str(t): float((ps < t).mean()) for t in (0.05, 0.01, 0.001)}; res["true_exposures"]["gates"] = len(ps)
ps = []
for _ in range(150):
    cal = [dict(counts=dict(Z=int(rng.poisson(B["Z"])), L=int(rng.poisson(B["L"])), V=int(rng.poisson(B["V"])))) for _ in range(24)]
    _, corners = calibration_corners(cal, 2.0)
    nz, nl, nv = gate(rng.uniform(0.75, 0.92), rng.uniform(0.7, 1.4)); ps.append(max(p_value(nz, nl, nv, c) for c in corners))
ps = np.array(ps); res["estimated_exposures_27_point_max"] = {str(t): float((ps < t).mean()) for t in (0.05, 0.01, 0.001)}; res["estimated_exposures_27_point_max"]["gates"] = len(ps)
lvl = D["consistency_test"]["route_level"] / 4
pw = {}
for name, kw in (("volume factor 0.9, gain 0.75, a = 0.7", dict(g=0.75, a=0.7, hV=0.9)),
                 ("beta 0.55, c = 0.85, gain 0.75", dict(g=0.75, a=0.85, A2=0.85 ** 2 * (1 + 0.55 ** 2 / 6)))):
    hits = sum(p_value(*gate(**kw), b) < lvl for _ in range(200)); pw[name] = "%d of 200 gates below %.5f" % (hits, lvl)
res["power_single_gate_at_frozen_level"] = pw
json.dump(res, open(sys.argv[1], "w"), indent=1, sort_keys=True); print(json.dumps(res, indent=1))
