#!/usr/bin/env python3
"""PROBE-0035 · clean replay.  Usage: python3 post-score/replay.py <empty work dir> [--rehearsal]
Run from the study directory of a clean copy.  Rebuilds the joint seed from the opened seeds, redraws the scored design,
reruns apparatus, predictor and evaluator, and redraws the figure; with --rehearsal also reruns the rehearsal.
Outputs are compared byte for byte, otherwise value by value (tolerance 1e-7)."""
import hashlib, json, math, os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
if any(work.iterdir()): sys.exit("work dir must be empty")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); ok = True
def run(*a): return subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, env=env, capture_output=True, text=True)
def same(a, b, t=1e-7):
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(same(a[k], b[k], t) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y, t) for x, y in zip(a, b))
    if isinstance(a, (bool, str)) or a is None or isinstance(b, (bool, str)) or b is None: return a == b
    return a == b or math.isclose(a, b, rel_tol=t, abs_tol=t)
def check(name, cond, note=""):
    global ok; ok = ok and bool(cond); print("%-72s %s %s" % (name, "HOLDS" if cond else "FAILS", note))
def compare(name, new, old):
    if new.read_bytes() == old.read_bytes(): check(name, True, "(byte-identical)")
    elif new.suffix == ".json": check(name, same(json.load(open(new)), json.load(open(old))), "(value-identical within 1e-7)")
    else: check(name, False)
S = json.load(open(ROOT / "sealing/seeds-opened.json")); sc = json.load(open(ROOT / "sealing/seed-commitment.json")); sh = lambda t: hashlib.sha256(t.encode()).hexdigest()
check("Agent B's opened seed matches the commitment made at the freeze", sh(S["agent_b_seed"]) == sc["sha256_of_the_seed_text"])
check("joint seed = SHA-256 of Agent B's seed followed by Agent A's", sh(S["agent_b_seed"] + S["agent_a_seed"]) == S["joint_seed"])
r = run("hidden/make_issue.py", "design.json", S["joint_seed"], work / "scored-design.json"); check("scored design redrawn from the joint seed", r.returncode == 0)
compare("issue/scored-design.json", work / "scored-design.json", ROOT / "issue/scored-design.json")
r = run("run_apparatus.py", work / "scored-design.json", "true", work / "readings.json"); check("apparatus reruns", r.returncode == 0); compare("issue/readings.json", work / "readings.json", ROOT / "issue/readings.json")
json.dump(json.load(open(work / "readings.json"))["calibration"], open(work / "calibration.json", "w"), indent=1, sort_keys=True)
r = run("run_predictor.py", work / "scored-design.json", work / "calibration.json", work / "predictions.json"); check("predictor reruns from the calibration reading alone", r.returncode == 0)
compare("issue/predictions.json", work / "predictions.json", ROOT / "issue/predictions.json")
r = run("evaluator/score.py", work / "scored-design.json", work / "readings.json", work / "predictions.json", work / "score.json"); check("frozen evaluator reruns", r.returncode == 0); compare("score.json", work / "score.json", ROOT / "score.json")
v = json.load(open(work / "score.json"))
check("verdict of record: PASS, 24 of 26, 3 charge and 3 gap pairs", v["verdict"] == "PASS: 24 of 26 runs graded; 3 charge and 3 gap pairs delivered; C within 0.020 rad on every graded run: True; rivals holding everywhere: none")
check("C and fixed C within 0.001 rad on every graded run", v["max_residual"]["C"] < 1e-3 and v["max_residual"]["C-fixed"] < 1e-3)
check("every gap pair reads equal phases within 0.001 rad", all(abs(p["contrast"]) < 1e-3 for p in v["pair_contrasts"] if p["pair"][2] == "gap"))
check("only the two deliberately fast runs refused", sorted(r["id"] for r in v["runs"] if r["refused"]) == ["N01", "N02"])
r = run("figure.py", ".", work / "figure.svg"); check("figure renders", r.returncode == 0); compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
if "--rehearsal" in sys.argv:
    r = run("rehearsal/run.py", work / "reh"); check("rehearsal reruns", r.returncode == 0); compare("rehearsal/out/summary.json", work / "reh/summary.json", ROOT / "rehearsal/out/summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
