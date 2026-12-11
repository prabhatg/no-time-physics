#!/usr/bin/env python3
"""PROBE-0032 · clean replay.  Usage: python3 post-score/replay.py <empty work dir>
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
r = run("transcribe.py", "inputs/transcriptions.json", "inputs/admissions.json", work / "readings.json"); check("transcriptions convert", r.returncode == 0); compare("inputs/readings.json", work / "readings.json", ROOT / "inputs" / "readings.json")
r = run("score.py", "design.json", work / "readings.json", work / "score.json"); check("frozen scorer runs", r.returncode == 0); compare("score.json", work / "score.json", ROOT / "score.json")
v = json.load(open(work / "score.json")); adm = json.load(open(ROOT / "inputs" / "admissions.json"))
check("verdict of record: UNRESOLVED-INCOMPLETE", v["verdict"] == "UNRESOLVED-INCOMPLETE: 3 identity rows in 1 interaction and 2 epoch classes; 0 cross-epoch pairs")
check("K = 7 from the structure alone, as fixed in the admissions", v["K"] == 7 == adm["primary_graph"]["K"] and v["pairs"] == [] and abs(v["family_limit"] - adm["primary_graph"]["family_limit"]) < 1e-12)
check("three rows inside; four without a value", sorted(k for k, x in v["rows"].items() if x["identity"] == "inside") == ["K/Phalaborwa", "Rb/Kovdor", "Rb/Phalaborwa"] and sum(x["identity"] == "unscoreable" for x in v["rows"].values()) == 4)
check("potassium row -0.76% at z -2.47; rubidium rows within 0.07%", abs(v["rows"]["K/Phalaborwa"]["z_range"][0] + 2.47) < 0.01 and max(abs(a) for k in ("Rb/Kovdor", "Rb/Phalaborwa") for a in v["rows"][k]["f_range"]) < 0.0007)
r = run("post-score/extras.py", ".", work / "extras.json"); check("checks after the score run", r.returncode == 0); compare("post-score/extras.json", work / "extras.json", ROOT / "post-score" / "extras.json")
e = json.load(open(work / "extras.json"))
check("sensitivity: ten uranium samples all above the counting ratio, none beyond the local limit", e["S2_uranium"]["all_ten_positive"] and e["S2_uranium"]["contrasts_beyond_local_limit"] == [] and e["S2_uranium"]["contrasts"] == 45)
check("sensitivity: 55 rhenium contrasts inside with the generic bound", e["S3_rhenium"]["all_variants_inside_local_limit"] == 55)
r = run("figure.py", ".", work / "figure.svg"); check("figure renders", r.returncode == 0); compare("figure.svg", work / "figure.svg", ROOT / "figure.svg")
r = run("rehearsal/make_synthetic.py", work / "reh"); check("rehearsal reruns", r.returncode == 0); compare("rehearsal/out/summary.json", work / "reh" / "summary.json", ROOT / "rehearsal" / "out" / "summary.json")
print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)
