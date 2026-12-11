#!/usr/bin/env python3
"""PROBE-0035 · run the apparatus on the calibration run and every held-out run.  Usage: python3 run_apparatus.py design.json <world> readings.json"""
import json, sys
from apparatus import sim
from common import geometry as G
d = json.load(open(sys.argv[1])); world = sys.argv[2]; out = {}
L0 = G.arc_length(G.path(d["calibration_run"]["loop"]))
def spec(h):
    x = dict(d["defaults"]); x.update(h)
    if "T" not in h and h["loop"]["kind"] != "static":
        f = max(1.0, G.arc_length(G.path(h["loop"])) / L0); x["T"] = d["defaults"]["T"] * f; x["steps"] = int(round(d["defaults"]["steps"] * f))
    return x
out["calibration"] = sim.run(spec(d["calibration_run"]), world)
for h in d["held_out"]: out[h["id"]] = sim.run(spec(h), world)
json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True)
