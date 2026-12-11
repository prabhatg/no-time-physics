#!/usr/bin/env python3
"""PROBE-0037 · rehearsal on public seeds with Agent B's stand-in predictor (not the scored predictor).
Usage: python3 rehearsal/run.py <out dir>.  Variants show that every verdict can occur:
  five public seeds as issued                                   -> expected PASS-HOLDOUT; BASELINE-BIASED; CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT
  the volume-only call substituted for E1 and E2 (r1)          -> FAIL-HOLDOUT and BASELINE-NOT-BIASED is impossible there, so primary fails
  one count added to one side of the gain-law pair (r1)         -> COLLISION-BROKEN
  the V counts of one primary route multiplied by 0.85 (r1)     -> CONSISTENCY-NOT-AS-REGISTERED (an unregistered single-channel gain)"""
import json, os, pathlib, subprocess, sys
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); summary = {}
def run(*a): return subprocess.run([sys.executable, *map(str, a)], check=True, env=env, capture_output=True, text=True).stdout.strip().splitlines()[-1]
score = lambda d, pub, calls, sc: run("evaluator/score.py", "design.json", pub, d / "vault", calls, sc)
for s in ("public-r1", "public-r2", "public-r3", "public-r4", "public-r5"):
    d = out / s; d.mkdir(exist_ok=True)
    run("apparatus/generator.py", "design.json", s, d / "public.json", d / "vault")
    subprocess.run([sys.executable, "rehearsal/predict_b_standin.py", str(d / "public.json"), str(d / "calls.json")], check=True, env=env)
    summary[s] = score(d, d / "public.json", d / "calls.json", d / "score.json")
d = out / "public-r1"; c = json.load(open(d / "calls.json"))
for v in c["calls"].values():
    if "volume_only" in v: v["E1"] = v["volume_only"]; v["E2"] = v["volume_only"]
json.dump(c, open(d / "calls-volume-only.json", "w"))
summary["volume-only-as-E1-E2"] = score(d, d / "public.json", d / "calls-volume-only.json", d / "score-volume-only.json")
t = json.load(open(d / "vault/truth.json")); p = json.load(open(d / "public.json"))
y = next(i for i in t if t[i]["label"] == "gainlaw-Y")
for r in p["routes"]:
    if r["id"] == y: r["counts"]["L"][1] += 1
json.dump(p, open(d / "public-broken.json", "w"))
subprocess.run([sys.executable, "rehearsal/predict_b_standin.py", str(d / "public-broken.json"), str(d / "calls-broken.json")], check=True, env=env)
summary["collision-broken"] = score(d, d / "public-broken.json", d / "calls-broken.json", d / "score-broken.json")
p = json.load(open(d / "public.json")); x = next(i for i in t if t[i]["label"] == "primary-P1-plus")
for r in p["routes"]:
    if r["id"] == x: r["counts"]["V"] = [int(round(0.85 * v)) for v in r["counts"]["V"]]
json.dump(p, open(d / "public-vgain.json", "w"))
subprocess.run([sys.executable, "rehearsal/predict_b_standin.py", str(d / "public-vgain.json"), str(d / "calls-vgain.json")], check=True, env=env)
summary["unregistered-V-gain-on-a-primary-route"] = score(d, d / "public-vgain.json", d / "calls-vgain.json", d / "score-vgain.json")
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True); print(json.dumps(summary, indent=1))
