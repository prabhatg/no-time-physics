#!/usr/bin/env python3
"""PROBE-0030 · clean replay.  Usage: python3 post-score/replay.py <empty work dir>
Run from the study directory of a clean copy.  Outputs are compared byte for byte, and value by value to 1e-9 otherwise."""
import json, math, os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
if any(work.iterdir()): sys.exit("work dir must be empty")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); ok = True
def run(*a): return subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, env=env, capture_output=True, text=True)
def same(a, b, tol=1e-9):
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(same(a[k], b[k], tol) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str) or isinstance(b, str): return a == b
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
def check(name, cond, note=""):
    global ok; ok = ok and bool(cond); print("%-66s %s %s" % (name, "HOLDS" if cond else "FAILS", note))
def compare(name, new, old):
    if new.read_bytes() == old.read_bytes(): check(name, True, "(byte-identical)")
    elif new.suffix == ".json": check(name, same(json.load(open(new)), json.load(open(old))), "(value-identical within 1e-9)")
    else: check(name, False)
for flag, rd, sc in (((), "readings.json", "score.json"), (("--s3-main-only",), "readings-s3-main-only.json", "score-s3-main-only.json")):
    r = run("transcribe.py", "inputs/transcriptions.json", "inputs/admissions.json", work / rd, *flag); check("transcriptions convert: " + rd, r.returncode == 0); compare(rd, work / rd, ROOT / "inputs" / rd)
    r = run("score.py", "design.json", work / rd, work / sc); check("frozen scorer runs on " + rd, r.returncode == 0); compare(sc, work / sc, ROOT / sc)
v = json.load(open(work / "score.json"))
check("verdict of record: UNRESOLVED-MODEL, 2 of 6", v["verdict"] == "UNRESOLVED-MODEL: 2 of 6 primary studies neither robustly inside nor outside" and v["model_unresolved"] == ["S3", "S4"])
check("no study robustly outside; four groups", v["robustly_outside"] == [] and len(v["groups"]) == 4 and v["unscoreable"] == ["S6"])
check("variant extremes -5.15 and +23.86", abs(v["studies"]["S3"]["z_range"][0] + 5.15) < 0.01 and abs(v["studies"]["S4"]["z_range"][1] - 23.86) < 0.01)
check("other reading of S3: still UNRESOLVED-MODEL, 1 of 6", json.load(open(work / "score-s3-main-only.json"))["verdict"].startswith("UNRESOLVED-MODEL: 1 of 6"))
r = run("post-score/extras.py", ".", work / "extras.json"); check("checks after the score run", r.returncode == 0); compare("post-score/extras.json", work / "extras.json", ROOT / "post-score" / "extras.json")
r = run("figure.py", work / "score.json", work / "figure.svg"); check("figure renders", r.returncode == 0)
if (work / "score.json").read_bytes() == (ROOT / "score.json").read_bytes(): compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
r = run("rehearsal/make_synthetic.py", work / "reh"); check("rehearsal reruns", r.returncode == 0); compare("rehearsal/out/summary.json", work / "reh" / "summary.json", ROOT / "rehearsal" / "out" / "summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
