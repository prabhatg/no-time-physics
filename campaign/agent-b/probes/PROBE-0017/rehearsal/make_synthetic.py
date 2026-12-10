"""Agent B · PROBE-0017 rehearsal.  Synthetic readings only; no measured value of a held-out pair is used as a reading.

Usage: python3 make_synthetic.py ../inputs/calibration.json OUTDIR      (standard library only)

Uncertainty sizes.  The first four are the published sizes Agent B had already seen or remembered before the freeze
(2.5e-7, 4.9e-7, 4.8e-6, 3.5e-6); the last four are guesses (2e-5, 1e-6, 1e-6, 1e-7).  Worlds: `universal` (every pair
reads zero); `alpha-edge` (rival E at the upper edge of the calibration's 95% interval); `hyperfine-only` (rival M with
k = 5e-6, which the calibration cannot see); and a power curve for each rival's coupling.
"""
import json, os, random, subprocess, sys
from statistics import NormalDist

cal_path, out = sys.argv[1], sys.argv[2]
cal = json.load(open(cal_path))
K = {k: v for k, v in cal["sensitivities"].items() if k != "source"}
src = cal["held_out_sources"]
ids = [s["id"] for s in src]
SIZE = dict(zip(ids, (2.5e-7, 4.9e-7, 4.8e-6, 3.5e-6, 2e-5, 1e-6, 1e-6, 1e-7)))
dK = {s["id"]: {c: K[s["pair"][0]][c] - K[s["pair"][1]][c] for c in ("alpha", "q", "mu")} for s in src}
here = os.path.dirname(os.path.abspath(__file__))
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(ids))
cpair = cal["calibration"]["pair"]
span_a = K[cpair[0]]["alpha"] - K[cpair[1]]["alpha"]
EDGE_E = float(cal["calibration"]["d"]) / span_a + 1.96 * float(cal["calibration"]["u"]) / abs(span_a)


def world(coupling, k, rng):
    return {"synthetic": True, "held_out": [{"id": i, "d": "%.4e" % (k * dK[i][coupling] + SIZE[i] * rng.gauss(0, 1)), "u": "%.4e" % SIZE[i], "sign_known": True} for i in ids]}


os.makedirs(out, exist_ok=True)
for name, w in (("universal", world("alpha", 0.0, random.Random(31))), ("alpha-edge", world("alpha", EDGE_E, random.Random(32))),
                ("hyperfine-only", world("mu", 5e-6, random.Random(33)))):
    json.dump(w, open(os.path.join(out, "synthetic-%s.json" % name), "w"), indent=1)
    subprocess.run([sys.executable, "-I", os.path.join(here, "..", "score.py"), cal_path, os.path.join(out, "synthetic-%s.json" % name),
                    os.path.join(out, "synthetic-%s-score.json" % name)], check=True, stdout=subprocess.DEVNULL)
sets, power = 20000, {}
grid = {"alpha": (0, 1e-8, 2e-8, 4e-8, 6e-8, 1e-7, 1e-6, EDGE_E), "q": (0, 1e-6, 3e-6, 6e-6, 1e-5, 2e-5, 1e-4), "mu": (0, 1e-6, 2e-6, 4e-6, 6e-6, 1e-5)}
for coupling, ks in grid.items():
    power[coupling] = {}
    for n, k in enumerate(ks):
        rng, fail = random.Random(4000 + 100 * list(grid).index(coupling) + n), 0
        for _ in range(sets):
            fail += any(abs(k * dK[i][coupling] / SIZE[i] + rng.gauss(0, 1)) > LIMIT for i in ids)
        power[coupling]["%.3g" % k] = fail / sets
json.dump({"study": "PROBE-0017 coverage of the decision rule", "synthetic": True, "sets_per_point": sets, "family_limit_99": LIMIT, "uncertainty_sizes": SIZE,
           "sensitivity_differences": dK, "alpha_edge_of_calibration_95": EDGE_E, "share_FAIL_TRANSFER_by_coupling": power},
          open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
print(json.dumps(power, indent=1))
