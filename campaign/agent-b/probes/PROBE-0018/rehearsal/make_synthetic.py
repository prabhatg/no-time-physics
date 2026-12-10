"""Agent B · PROBE-0018 rehearsal.  Synthetic readings only; no measured value of a held-out reading is used.

Usage: python3 make_synthetic.py ../inputs/calibration.json OUTDIR      (standard library only)

Uncertainty sizes 0.09, 0.10 and 0.17 are the sizes Agent B remembers for the three readings, not checked.  The two
Sgr A* readings share one image, so their errors are drawn with correlation 0.9, a guess.  Worlds: `point-mass` (true
delta in the middle of the candidate band for both objects); `dark-star` (true delta -0.4557); and, for each true
delta on a grid, the share of sets that end FAIL-TRANSFER and the share in which each rival is excluded.
"""
import json, os, random, subprocess, sys
from statistics import NormalDist

cal_path, out = sys.argv[1], sys.argv[2]
cal = json.load(open(cal_path))
ids = [s["id"] for s in cal["held_out_sources"]]
SIZE, RHO = (0.09, 0.10, 0.17), 0.9
LO, HI = cal["candidate"]["band"]
RIV = {k: v["delta"] for k, v in cal["rivals"].items()}
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(ids))
here = os.path.dirname(os.path.abspath(__file__))


def draw(true, rng):
    a, b, c = rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1)
    return [true + SIZE[0] * a, true + SIZE[1] * (RHO * a + (1 - RHO * RHO) ** 0.5 * b), true + SIZE[2] * c]


def world(true, rng):
    return {"synthetic": True, "held_out": [{"id": i, "delta": "%.4f" % d, "u_plus": "%.2f" % s, "u_minus": "%.2f" % s} for i, d, s in zip(ids, draw(true, rng), SIZE)]}


zb = lambda d, s: 0.0 if LO <= d <= HI else (d - (HI if d > HI else LO)) / s
os.makedirs(out, exist_ok=True)
for name, w in (("point-mass", world((LO + HI) / 2, random.Random(41))), ("dark-star", world(RIV["D"], random.Random(42)))):
    json.dump(w, open(os.path.join(out, "synthetic-%s.json" % name), "w"), indent=1)
    subprocess.run([sys.executable, "-I", os.path.join(here, "..", "score.py"), cal_path, os.path.join(out, "synthetic-%s.json" % name),
                    os.path.join(out, "synthetic-%s-score.json" % name)], check=True, stdout=subprocess.DEVNULL)
sets, table = 20000, {}
for n, true in enumerate((HI, (LO + HI) / 2, LO, RIV["X"], 0.15, 0.25, 0.35, -0.15, RIV["Q"], -0.35, RIV["D"])):
    rng, fail, excl = random.Random(5000 + n), 0, {k: 0 for k in RIV}
    for _ in range(sets):
        ds = draw(true, rng)
        fail += any(abs(zb(d, s)) > LIMIT for d, s in zip(ds, SIZE))
        for k, t in RIV.items():
            excl[k] += any(abs((d - t) / s) > LIMIT for d, s in zip(ds, SIZE))
    table["%+.4f" % true] = {"FAIL_TRANSFER": fail / sets, **{"rival_%s_excluded" % k: v / sets for k, v in excl.items()}}
json.dump({"study": "PROBE-0018 coverage of the decision rule", "synthetic": True, "sets_per_point": sets, "family_limit_99": LIMIT, "uncertainty_sizes": SIZE,
           "correlation_of_the_two_SgrA_readings": RHO, "candidate_band": [LO, HI], "rival_deltas": RIV, "by_true_delta": table},
          open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
for k, v in table.items():
    print(k, {a: round(b, 3) for a, b in v.items()})
