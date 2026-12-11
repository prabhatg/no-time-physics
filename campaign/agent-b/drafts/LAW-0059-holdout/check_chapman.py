#!/usr/bin/env python3
"""Agent B · draft check (no count): bias of the Chapman two-receiver estimator ((nA+1)(nB+1)/(nAB+1)) - 1 when marks are
heterogeneous (strong and weak marks that both receivers favour alike), against independent per-mark losses.
Usage: python3 check_chapman.py   (seeded)"""
import json
import numpy as np
rng = np.random.default_rng(590059)
def run(N, frac_weak, p_strong=(0.9, 0.85), p_weak=(0.3, 0.25), reps=400):
    est = []
    for _ in range(reps):
        weak = rng.random(N) < frac_weak
        pa = np.where(weak, p_weak[0], p_strong[0]); pb = np.where(weak, p_weak[1], p_strong[1])
        a = rng.random(N) < pa; b = rng.random(N) < pb
        nA, nB, nAB = a.sum(), b.sum(), (a & b).sum()
        est.append((nA + 1) * (nB + 1) / (nAB + 1) - 1)
    return float(np.mean(est) / N - 1)
out = {"homogeneous marks (independent losses), route 100": run(100, 0.0),
       "homogeneous marks, route 104": run(104, 0.0),
       "20% weak marks, route 100": run(100, 0.2),
       "40% weak marks, route 104": run(104, 0.4)}
b100, b104 = out["20% weak marks, route 100"], out["40% weak marks, route 104"]
out["interval ratio read 104/100 under heterogeneity (truth 1.04)"] = float(1.04 * (1 + b104) / (1 + b100))
print(json.dumps(out, indent=1))
