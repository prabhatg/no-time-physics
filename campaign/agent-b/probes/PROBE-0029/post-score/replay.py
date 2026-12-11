#!/usr/bin/env python3
"""PROBE-0029 · clean replay.  Usage: python3 post-score/replay.py <empty work dir>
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
for flag, rd, sc in (((), "readings.json", "score.json"), (("--programmed-exact",), "readings-programmed-exact.json", "score-programmed-exact.json")):
    r = run("transcribe.py", "inputs/transcriptions.json", work / rd, *flag); check("transcriptions convert: " + rd, r.returncode == 0); compare(rd, work / rd, ROOT / "inputs" / rd)
    r = run("score.py", "design.json", work / rd, work / sc); check("frozen scorer runs on " + rd, r.returncode == 0); compare(sc, work / sc, ROOT / sc)
v = json.load(open(work / "score.json")); w = json.load(open(work / "score-programmed-exact.json"))
check("verdict of record: UNRESOLVED-INCOMPLETE, 0 rows", v["verdict"] == "UNRESOLVED-INCOMPLETE: 0 conclusive primary rows in 0 classes" and v["fails"] == [])
check("declared secondary: UNRESOLVED-INCOMPLETE, 1 row in 1 class", w["verdict"] == "UNRESOLVED-INCOMPLETE: 1 conclusive primary rows in 1 classes" and w["conclusive"] == ["A3"] and w["fails"] == [])
a = w["rows"]["A3"]["floors"]; check("squeezed clock: 0.383 of the probe floor (z -8.17), 115 x the joint floor", abs(a["B2"]["ratio_to_floor"] - 0.3832) < 1e-3 and abs(a["B2"]["z"] + 8.17) < 0.01 and abs(a["B3"]["ratio_to_floor"] - 114.97) < 0.01 and w["separation_B2_from_B3"] == ["A3"])
check("lattice comparison unscored under both readings", v["rows"]["A2"]["floors"]["B2"]["status"] == "unscored" and w["rows"]["A2"]["floors"]["B2"]["status"] == "unscored")
r = run("post-score/extras.py", ".", work / "extras.json"); check("checks after the score run", r.returncode == 0); compare("post-score/extras.json", work / "extras.json", ROOT / "post-score" / "extras.json")
r = run("figure.py", work / "score-programmed-exact.json", work / "figure.svg"); check("figure renders", r.returncode == 0)
if (work / "score-programmed-exact.json").read_bytes() == (ROOT / "score-programmed-exact.json").read_bytes(): compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
r = run("rehearsal/make_synthetic.py", work / "reh"); check("rehearsal reruns", r.returncode == 0); compare("rehearsal/out/summary.json", work / "reh" / "summary.json", ROOT / "rehearsal" / "out" / "summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
