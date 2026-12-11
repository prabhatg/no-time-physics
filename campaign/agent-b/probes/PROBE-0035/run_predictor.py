#!/usr/bin/env python3
"""PROBE-0035 · predictions of every rival for every held-out run, from the run specifications and the calibration reading only.
Usage: python3 run_predictor.py design.json calibration_reading.json predictions.json"""
import json, sys
from predictor import rivals
d = json.load(open(sys.argv[1])); cal = json.load(open(sys.argv[2]))["T"]["phase"]
k = rivals.calibrate(d["calibration_run"], cal); out = {"_k": k}
for h in d["held_out"]: out[h["id"]] = rivals.predict(h, k)
json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True)
