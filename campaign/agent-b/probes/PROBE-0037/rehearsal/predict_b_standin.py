#!/usr/bin/env python3
"""PROBE-0037 · Agent B's STAND-IN predictor, used only in the rehearsal before the freeze.  It is not the scored predictor:
Agent A writes and commits its own forecasts for both clocks from the public packet.  It reads only the public packet.
Usage: python3 rehearsal/predict_b_standin.py public.json calls.json
Per gate: E1 = (n_V/b_V)/(n_L/b_L), E2 = (n_L/b_L)/(n_Z/b_Z), volume_only = sqrt(n_V/b_V) (the T627 baseline), with b_j the
calibration means.  Clock call = sum over gates of scale x nominal per-gate reading for the commanded sign."""
import json, math, sys
from statistics import mean
pub = json.load(open(sys.argv[1])); cal = pub["calibration"]
b = {j: mean(r["counts"][j] for r in cal) for j in "VLZ"}
nom = {s: dict(cycles=mean(r["cycles"] for r in cal if r["sign"] == s),
               hazard=mean(-math.log(r["survived"] / r["trials"]) for r in cal if r["sign"] == s)) for s in (-1, 1)}
calls = {}
for r in pub["routes"]:
    n = r["counts"]; G = len(r["sign"])
    if any(min(n[j]) <= 0 for j in "VLZ"): calls[r["id"]] = {"refused": "zero count in a channel"}; continue
    sc = dict(E1=[(n["V"][g] / b["V"]) / (n["L"][g] / b["L"]) for g in range(G)],
              E2=[(n["L"][g] / b["L"]) / (n["Z"][g] / b["Z"]) for g in range(G)],
              volume_only=[math.sqrt(n["V"][g] / b["V"]) for g in range(G)])
    calls[r["id"]] = {rv: dict(cycles=math.fsum(x * nom[s]["cycles"] for x, s in zip(v, r["sign"])),
                               hazard=math.fsum(x * nom[s]["hazard"] for x, s in zip(v, r["sign"])),
                               route_interval_units=math.fsum(v)) for rv, v in sc.items()}
json.dump(dict(exposures=b, nominal={str(k): v for k, v in nom.items()}, calls=calls), open(sys.argv[2], "w"), indent=1, sort_keys=True)
