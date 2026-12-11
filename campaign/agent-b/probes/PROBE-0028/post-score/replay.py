#!/usr/bin/env python3
"""PROBE-0028 · clean replay.  Usage: python3 post-score/replay.py <empty work dir>
Run from the study directory of a clean copy.  Reports are compared byte for byte; where bytes differ (older
interpreters print floats in the same way but sum in another order) they are compared value by value to 1e-9."""
import json, math, os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
if any(work.iterdir()): sys.exit("work dir must be empty")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1"); ok = True
def run(*a):
    return subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, env=env, capture_output=True, text=True)
def same(a, b, tol=1e-9):
    if type(a) != type(b) and not (isinstance(a, (int, float)) and isinstance(b, (int, float))): return False
    if isinstance(a, dict): return a.keys() == b.keys() and all(same(a[k], b[k], tol) for k in a)
    if isinstance(a, list): return len(a) == len(b) and all(same(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float): return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
    return a == b
def check(name, cond, note=""):
    global ok; ok = ok and bool(cond); print("%-58s %s %s" % (name, "HOLDS" if cond else "FAILS", note))
def compare(name, new, old):
    if new.read_bytes() == old.read_bytes(): check(name, True, "(byte-identical)")
    elif new.suffix == ".json": check(name, same(json.load(open(new)), json.load(open(old))), "(value-identical within 1e-9)")
    else: check(name, False)
r = run("inputs/plate_check.py"); check("plate formulas against the exact transformation", r.stdout.strip().endswith("ALL HOLD"))
r = run("inputs/transcribe.py", "--selftest"); check("transcription helper self-test", r.stdout.strip().endswith("SELFTEST OK"))
r = run("inputs/transcribe.py", "inputs/transcriptions.json", work / "readings"); check("transcriptions convert", r.returncode == 0)
for n in ("readings.json", "readings-provisional.json", "readings-silica-absolute.json"): compare("readings: " + n, work / "readings" / n, ROOT / "inputs" / n)
for rd, sc in (("readings.json", "score.json"), ("readings-provisional.json", "score-provisional.json"), ("readings-silica-absolute.json", "score-silica-absolute.json")):
    r = run("score.py", "design.json", work / "readings" / rd, work / sc); check("frozen scorer runs on " + rd, r.returncode == 0); compare("score: " + sc, work / sc, ROOT / sc)
v = json.load(open(work / "score.json")); check("verdict of record is PASS with 8 scoreable of 11", v["verdict"].startswith("PASS") and v["primary_scoreable"] == 8 and v["primary_registered"] == 11)
check("closest reading is the 1977 ring at +2.89", abs(v["readings"]["D3"]["z"] - 2.89) < 0.005)
r = run("post-score/extras.py", ".", work / "extras.json"); check("post-score checks run", r.returncode == 0); compare("post-score: extras.json", work / "extras.json", ROOT / "post-score" / "extras.json")
r = run("figure.py", work / "score.json", work / "figure.svg"); check("figure renders", r.returncode == 0)
if (work / "score.json").read_bytes() == (ROOT / "score.json").read_bytes(): compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
else: print("%-58s %s" % ("figure.svg", "not compared (score not byte-identical on this interpreter)"))
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
