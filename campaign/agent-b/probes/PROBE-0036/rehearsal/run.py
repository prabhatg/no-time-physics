#!/usr/bin/env python3
"""PROBE-0036 · rehearsal on public seeds with Agent A's untouched predictor (copied from f4b464d5, SHA-256 recorded in
README).  Usage: python3 rehearsal/run.py <out dir>.  Variants show every verdict occurs:
  five public seeds as issued                                          -> expected PASS-HOLDOUT; COLLISIONS-EXACT
  the predictor's pooled call substituted for its tagged call          -> FAIL-HOLDOUT
  one count added to one side of the source-drift pair in the packet   -> COLLISION-BROKEN (and the tagged call moves)"""
import json, os, pathlib, subprocess, sys, shutil
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); summary = {}
py = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, env=env, capture_output=True, text=True).stdout.strip().splitlines()[-1]
for s in ("public-r1", "public-r2", "public-r3", "public-r4", "public-r5"):
    d = out / s; d.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "apparatus/generator.py", "design.json", s, str(d / "public.json"), str(d / "vault")], check=True, env=env, capture_output=True)
    subprocess.run([sys.executable, "rehearsal/predict_agent_a_f4b464d5.py", str(d / "public.json"), str(d / "calls.json")], check=True, env=env)
    summary[s] = py("evaluator/score.py", "design.json", d / "public.json", d / "vault", d / "calls.json", d / "score.json")
d = out / "public-r1"; c = json.load(open(d / "calls.json"))
for i, v in c["calls"].items():
    if "pooled" in v: v["tagged"] = v["pooled"]
json.dump(c, open(d / "calls-pooled-as-tagged.json", "w"))
summary["pooled-as-tagged"] = py("evaluator/score.py", "design.json", d / "public.json", d / "vault", d / "calls-pooled-as-tagged.json", d / "score-pooled.json")
t = json.load(open(d / "vault/truth.json")); p = json.load(open(d / "public.json")); y = next(i for i in t if t[i]["label"] == "drift-Y")
for r in p["routes"]:
    if r["id"] == y: r["counts"][1] += 1
json.dump(p, open(d / "public-broken.json", "w"))
subprocess.run([sys.executable, "rehearsal/predict_agent_a_f4b464d5.py", str(d / "public-broken.json"), str(d / "calls-broken.json")], check=True, env=env)
summary["collision-broken"] = py("evaluator/score.py", "design.json", d / "public-broken.json", d / "vault", d / "calls-broken.json", d / "score-broken.json")
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True); print(json.dumps(summary, indent=1))
