"""Agent B · PROBE-0016 rehearsal.  Synthetic readings only; no measured value of a held-out determination.

Usage: python3 make_synthetic.py ../inputs/calibration.json OUTDIR      (standard library only)

The four uncertainty sizes are round numbers consistent with the positions of the held-out rows in a table ordered by
uncertainty: 1.9, 2.4, 4 and 5 parts per million.  Worlds: `one-k` (every thermometer reads the calibration value);
`noise-high` (the three noise thermometers read 10 parts per million high); a power curve for an offset common to all
four held-out determinations.
"""
import json, os, random, subprocess, sys
from statistics import NormalDist

cal_path, out = sys.argv[1], sys.argv[2]
cal = json.load(open(cal_path))
ids = [s["id"] for s in cal["held_out_sources"]]
klass = {s["id"]: s["class"] for s in cal["held_out_sources"]}
SIZE = dict(zip(ids, (1.9, 2.4, 4.0, 5.0)))                      # parts per million
K0, UC = float(cal["calibration"]["k"]), float(cal["calibration"]["u"])
PPM = 1.380649e-6                                                # one part per million in units of 1e-23 J/K
here = os.path.dirname(os.path.abspath(__file__))
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(ids))


def world(offset, rng, noise_only=False):
    rows = []
    for i in ids:
        shift = offset if (not noise_only or klass[i] == "noise") else 0.0
        rows.append({"id": i, "k": "%.8f" % (K0 + (shift + SIZE[i] * rng.gauss(0, 1)) * PPM), "u": "%.8f" % (SIZE[i] * PPM)})
    return {"synthetic": True, "held_out": rows}


os.makedirs(out, exist_ok=True)
for name, w in (("one-k", world(0.0, random.Random(21))), ("noise-high", world(10.0, random.Random(22), noise_only=True))):
    json.dump(w, open(os.path.join(out, "synthetic-%s.json" % name), "w"), indent=1)
    subprocess.run([sys.executable, "-I", os.path.join(here, "..", "score.py"), cal_path, os.path.join(out, "synthetic-%s.json" % name), os.path.join(out, "synthetic-%s-score.json" % name)], check=True, stdout=subprocess.DEVNULL)
sets, power = 20000, {}
for offset in (0, 3, 5, 8, 10, 15):
    rng, fail = random.Random(3000 + offset), 0
    for _ in range(sets):
        w = world(float(offset), rng)
        fail += any(abs((float(h["k"]) - K0) / (float(h["u"]) ** 2 + UC ** 2) ** 0.5) > LIMIT for h in w["held_out"])
    power[str(offset)] = fail / sets
json.dump({"study": "PROBE-0016 coverage of the decision rule", "synthetic": True, "sets_per_offset": sets, "family_limit_99": LIMIT, "uncertainty_sizes_ppm": SIZE,
           "share_FAIL_TRANSFER_by_common_offset_ppm": power}, open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
print(json.dumps(power))
