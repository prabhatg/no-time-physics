"""Agent B · PROBE-0015 rehearsal.  Synthetic readings only; no measured value.

Usage: python3 make_synthetic.py ../inputs/calibration.json OUTDIR      (standard library only)

Writes three synthetic reading files and a coverage study.  The seven uncertainty sizes are round numbers of the size
Agent B remembers for the registered sources (0.004 to 0.033 fm); they are not transcribed from any paper.
Worlds: `one-length` (every source reads the candidate), `older-value` (every source reads the rival's central value),
`one-high` (one precise source reads 4 of its own uncertainties high), `understated` (true scatter twice the quoted).
"""
import json, os, random, subprocess, sys

cal_path, out = sys.argv[1], sys.argv[2]
cal = json.load(open(cal_path))
ids = [s["id"] for s in cal["held_out_sources"]]
SIZE = dict(zip(ids, (0.0095, 0.013, 0.010, 0.004, 0.005, 0.014, 0.033)))
c, r = float(cal["candidate"]["value_fm"]), float(cal["rival"]["value_fm"])
here = os.path.dirname(os.path.abspath(__file__))


def world(name, rng):
    rows = []
    for i in ids:
        centre = {"one-length": c, "older-value": r, "one-high": c + (4 * SIZE[i] if i == "Brandt-2022" else 0), "understated": c}[name]
        spread = SIZE[i] * (2 if name == "understated" else 1)
        rows.append({"id": i, "value_fm": "%.4f" % (centre + spread * rng.gauss(0, 1)), "u_total_fm": "%.4f" % SIZE[i]})
    return {"synthetic": True, "world": name, "held_out": rows}


os.makedirs(out, exist_ok=True)
for name, seed in (("one-length", 11), ("older-value", 12), ("one-high", 13)):
    w = world(name, random.Random(seed))
    json.dump(w, open(os.path.join(out, "synthetic-%s.json" % name), "w"), indent=1)
    subprocess.run([sys.executable, "-I", os.path.join(here, "..", "score.py"), cal_path, os.path.join(out, "synthetic-%s.json" % name), os.path.join(out, "synthetic-%s-score.json" % name)], check=True, stdout=subprocess.DEVNULL)
# coverage in-process: the decision only, same arithmetic as score.py
from statistics import NormalDist
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(ids))
uc, ur = float(cal["candidate"]["u_fm"]), float(cal["rival"]["u_fm"])
cover, sets = {}, 20000
for name in ("one-length", "older-value", "one-high", "understated"):
    rng, tally = random.Random(2026 + len(name)), {}
    for _ in range(sets):
        w = world(name, rng)
        v = [(float(h["value_fm"]), float(h["u_total_fm"])) for h in w["held_out"]]
        c_ok = all(abs((x - c) / (u * u + uc * uc) ** 0.5) <= LIMIT for x, u in v)
        r_ok = all(abs((x - r) / (u * u + ur * ur) ** 0.5) <= LIMIT for x, u in v)
        k = "FAIL-TRANSFER" if not c_ok else "PASS" if not r_ok else "UNRESOLVED"
        tally[k] = tally.get(k, 0) + 1
    cover[name] = {k: v / sets for k, v in sorted(tally.items())}
json.dump({"study": "PROBE-0015 coverage of the decision rule", "synthetic": True, "sets_per_world": sets, "family_limit_99": LIMIT, "uncertainty_sizes_fm": SIZE, "worlds": cover},
          open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
print(json.dumps(cover))
