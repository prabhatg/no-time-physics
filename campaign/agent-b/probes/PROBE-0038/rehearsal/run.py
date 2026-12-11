#!/usr/bin/env python3
"""PROBE-0038 · rehearsal on public seeds with Agent A's draft reader copied untouched (94d33b5c), before the freeze.
Usage: python3 rehearsal/run.py <out dir>.  Variants show that every failing verdict can occur:
  five public seeds as issued                                  -> expected PASS-HOLDOUT; GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT; WITNESS-OK
  F replaced by the E1 call (no gate scales) (r1)              -> FAIL-HOLDOUT; GAIN-LAW-NOT-BROKEN
  F on the low-contrast run replaced by a call (r1)            -> REFUSAL-NOT-AS-REGISTERED
  one count added to one gate fringe of co-scaled world Y (r1) -> COLLISION-BROKEN
  every calibration phase-step record replaced by its baseline -> WITNESS-FAILED"""
import json, os, pathlib, subprocess, sys
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); summary = {}
def run(*a): return subprocess.run([sys.executable, *map(str, a)], check=True, env=env, capture_output=True, text=True).stdout.strip().splitlines()[-1]
reader = "rehearsal/predict_agent_a_94d33b5c.py"
score = lambda d, pub, calls, sc: run("evaluator/score.py", "design.json", pub, d / "vault", calls, sc)
for s in ("public-r1", "public-r2", "public-r3", "public-r4", "public-r5"):
    d = out / s; d.mkdir(exist_ok=True)
    run("apparatus/generator.py", "design.json", s, d / "public.json", d / "vault")
    subprocess.run([sys.executable, reader, str(d / "public.json"), str(d / "calls.json")], check=True, env=env)
    summary[s] = score(d, d / "public.json", d / "calls.json", d / "score.json")
d = out / "public-r1"; t = json.load(open(d / "vault/truth.json")); lab = {v["label"]: k for k, v in t.items()}
c = json.load(open(d / "calls.json"))
for v in c["calls"].values():
    if "F" in v and "E1" in v: v["F"] = dict(v["E1"])
json.dump(c, open(d / "calls-F-as-E1.json", "w")); summary["F-replaced-by-E1"] = score(d, d / "public.json", d / "calls-F-as-E1.json", d / "score-F-as-E1.json")
c = json.load(open(d / "calls.json")); c["calls"][lab["low-contrast"]]["F"] = dict(c["calls"][lab["primary-P1-plus"]]["F"])
json.dump(c, open(d / "calls-low-called.json", "w")); summary["low-contrast-called"] = score(d, d / "public.json", d / "calls-low-called.json", d / "score-low-called.json")
p = json.load(open(d / "public.json"))
for r in p["routes"]:
    if r["id"] == lab["coscaled-Y"]: r["fringe"][1][10] += 1
json.dump(p, open(d / "public-broken.json", "w"))
subprocess.run([sys.executable, reader, str(d / "public-broken.json"), str(d / "calls-broken.json")], check=True, env=env)
summary["collision-broken"] = score(d, d / "public-broken.json", d / "calls-broken.json", d / "score-broken.json")
p = json.load(open(d / "public.json"))
for r in p["calibration"]: r["fringe_phase_step"] = list(r["fringe"])
json.dump(p, open(d / "public-nostep.json", "w"))
summary["no-phase-step"] = score(d, d / "public-nostep.json", d / "calls.json", d / "score-nostep.json")
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True); print(json.dumps(summary, indent=1))
