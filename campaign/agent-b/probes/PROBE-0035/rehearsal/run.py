#!/usr/bin/env python3
"""PROBE-0035 · rehearsal: the frozen apparatus, predictor and evaluator on four variants, so that every verdict occurs.
Usage: python3 rehearsal/run.py <out dir>   (from the study directory).  Variants:
  true world, full held-out set                        -> expected PASS
  lab-mimic world (lab-axis projection law), full set  -> expected FAIL-C (caught by the rigid rotations)
  true world without the rigid rotations R1-R5         -> expected UNRESOLVED-EQUIVALENT (L passes too)
  true world with every traversal 200 times faster     -> expected UNRESOLVED-REFUSED
  two public seeds through hidden/make_issue.py -> scored design -> evaluator (tests the conversion; Agent A's last look)"""
import json, os, pathlib, subprocess, sys
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
base = json.load(open("design.json")); summary = {}
def go(name, design, world):
    d = out / name; d.mkdir(exist_ok=True); json.dump(design, open(d / "design.json", "w"), indent=1)
    py = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, env=env, capture_output=True, text=True).stdout.strip()
    py("run_apparatus.py", d / "design.json", world, d / "readings.json")
    json.dump(json.load(open(d / "readings.json"))["calibration"], open(d / "calibration.json", "w"))
    py("run_predictor.py", d / "design.json", d / "calibration.json", d / "predictions.json")
    summary[name] = py("evaluator/score.py", d / "design.json", d / "readings.json", d / "predictions.json", d / "score.json")
go("true-full", base, "true")
go("lab-mimic-full", base, "lab-mimic")
nr = dict(base); nr["held_out"] = [h for h in base["held_out"] if not h["id"].startswith("R")]; nr["minimum_graded_runs"] = 15
go("true-without-rotations", nr, "true")
fast = json.loads(json.dumps(base)); fast["defaults"] = {"T": 0.01, "steps": 400}; fast["calibration_run"]["T"] = 2.0; fast["calibration_run"]["steps"] = 6000
go("true-fast", fast, "true")
for seed in ("public-a", "public-b"):
    sd = out / ("scored-design-%s.json" % seed)
    subprocess.run([sys.executable, "hidden/make_issue.py", "design.json", seed, str(sd)], check=True, env=env)
    go("public-seed-" + seed, json.load(open(sd)), "true")
nop = json.loads(json.dumps(base)); nop["pairs"] = [p for p in base["pairs"] if p[2] != "gap"]
go("true-no-gap-pair", nop, "true")
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True); print(json.dumps(summary, indent=1))
