#!/usr/bin/env python3
"""PROBE-0031 · clean replay.  Usage: python3 post-score/replay.py <empty work dir>
Run from the study directory of a clean copy.  Outputs are compared byte for byte, and value by value to 1e-9 where
an older interpreter prints or sums differently."""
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
    global ok; ok = ok and bool(cond); print("%-62s %s %s" % (name, "HOLDS" if cond else "FAILS", note))
def compare(name, new, old):
    if new.read_bytes() == old.read_bytes(): check(name, True, "(byte-identical)")
    elif new.suffix == ".json": check(name, same(json.load(open(new)), json.load(open(old))), "(value-identical within 1e-9)")
    else: check(name, False)
r = run("transcribe.py", "inputs/transcriptions.json", "inputs/admissions.json", work / "readings.json"); check("transcriptions convert", r.returncode == 0)
compare("readings.json", work / "readings.json", ROOT / "inputs" / "readings.json")
r = run("score.py", "design.json", work / "readings.json", work / "score.json"); check("frozen scorer runs", r.returncode == 0); compare("score.json", work / "score.json", ROOT / "score.json")
v = json.load(open(work / "score.json"))
check("verdict of record: UNRESOLVED-INCOMPLETE, 2 states, 1 sector", v["verdict"] == "UNRESOLVED-INCOMPLETE: 2 scoreable primary states in 1 sectors" and v["primary_registered"] == 4)
check("sodium +0.41, rubidium -0.17", abs(v["readings"]["A1"]["z"] - 0.411) < 0.002 and abs(v["readings"]["A3"]["z"] + 0.173) < 0.002)
check("strontium apart at +15.2; pion energy row at +2.11", abs(v["readings"]["A4"]["z"] - 15.196) < 0.01 and abs(v["energy_rows"]["P1"]["z"] - 2.114) < 0.002)
r = run("post-score/extras.py", ".", work / "extras.json"); check("checks after the score run", r.returncode == 0); compare("post-score/extras.json", work / "extras.json", ROOT / "post-score" / "extras.json")
r = run("figure.py", work / "score.json", work / "figure.svg"); check("figure renders", r.returncode == 0)
if (work / "score.json").read_bytes() == (ROOT / "score.json").read_bytes(): compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
else: print("%-62s %s" % ("figure.svg", "not compared (score not byte-identical on this interpreter)"))
r = run("rehearsal/make_synthetic.py", work / "reh"); check("rehearsal reruns", r.returncode == 0); compare("rehearsal/out/summary.json", work / "reh" / "summary.json", ROOT / "rehearsal" / "out" / "summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
