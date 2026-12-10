"""Agent B · PROBE-0011 · pre-freeze coverage study of the decision rule.  Standard library only.  Synthetic.

Usage: python3 coverage.py ../inputs/calibration.json OUT.json      (run from this directory)

Draws invented readings of the sizes in make_synthetic.py for four true offsets and three degrees of sharing of the
grouped systematics (rho = 0, 0.5, 1) and applies the frozen scorer.  5,000 sets per cell, fixed seed.
"""
import json, random, sys
sys.path.insert(0, "..")
from score import score
from make_synthetic import SIZES, C, L

cal = json.load(open(sys.argv[1]))
out = {"study": "PROBE-0011", "synthetic": True, "sets_per_cell": 5000, "cells": []}
for truth in (0.0, 3.0e-6, 6.0e-6, 2.4e-5):
    for rho in (0.0, 0.5, 1.0):
        g = random.Random("PROBE-0011|coverage|%r|%r" % (truth, rho))
        tally = {"PASS": 0, "FAIL-TRANSFER": 0, "UNRESOLVED": 0}
        independent_outside = 0
        for _ in range(5000):
            common = g.gauss(0, 1)
            held = [{"id": rid, "shared_group": "LNGS", "baseline_m": L, "stat_ns": st, "sys_ns": sy,
                     "dt_ns": truth * L / C * 1e9 + st * g.gauss(0, 1) + sy * (rho ** 0.5 * common + (1 - rho) ** 0.5 * g.gauss(0, 1))} for rid, st, sy in SIZES]
            held.append({"id": "synthetic-elsewhere", "shared_group": "", "eps": truth + 1.1e-6 * g.gauss(0, 1), "eps_total": 1.1e-6})
            s = score(cal, {"held_out": held})
            tally[s["verdict"].split(":")[0]] += 1
            independent_outside += not s["candidate_one_speed"]["independent"]["inside"]
        out["cells"].append({"true_eps": truth, "rho": rho, "verdicts": tally, "candidate_outside_with_independent_sd": independent_outside})
json.dump(out, open(sys.argv[2], "w"), indent=1)
open(sys.argv[2], "a").write("\n")
