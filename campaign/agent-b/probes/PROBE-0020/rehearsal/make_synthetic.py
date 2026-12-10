"""Agent B · PROBE-0020 rehearsal.  Synthetic readings only; no measured value of a held-out reading is used.

Usage: python3 make_synthetic.py ../inputs/calibration.json OUTDIR      (standard library only)

Uncertainty sizes 3.0, 3.3, 5.2 and 1.9 km/s/Mpc are what Agent B remembers or guesses for the four methods; none was
checked.  A second set doubles the last one, because that paper may give a statistical uncertainty only.
Worlds: every instrument reads the ruler's value; every instrument reads the ladder's; every instrument reads 70.
"""
import json, os, random, subprocess, sys
from statistics import NormalDist

cal_path, out = sys.argv[1], sys.argv[2]
cal = json.load(open(cal_path))
ids = [s["id"] for s in cal["held_out_sources"]]
C = {k: (float(v["H0"]), float(v["u"])) for k, v in cal["calibrations"].items()}
LIMIT, Z2 = NormalDist().inv_cdf(1 - 0.005 / len(ids)), 2.5758293035489004
here = os.path.dirname(os.path.abspath(__file__))
SIZES = {"remembered": (3.0, 3.3, 5.2, 1.9), "last doubled": (3.0, 3.3, 5.2, 3.8)}


def transfers(hs, size, Hc, uc):
    k1 = max(abs((h - Hc) / (s * s + uc * uc) ** 0.5) for h, s in zip(hs, size)) <= LIMIT
    w = [s ** -2 for s in size]
    mean, sd = sum(a * h for a, h in zip(w, hs)) / sum(w), sum(w) ** -0.5
    return k1 and abs((mean - Hc) / (sd * sd + uc * uc) ** 0.5) <= Z2


def verdict(hs, size):
    r, l = transfers(hs, size, *C["ruler"]), transfers(hs, size, *C["ladder"])
    return "UNRESOLVED" if r and l else "PASS" if r else "FAIL, ladder transfers" if l else "FAIL, neither"


os.makedirs(out, exist_ok=True)
for name, truth, seed in (("ruler-world", C["ruler"][0], 51), ("ladder-world", C["ladder"][0], 52)):
    rng = random.Random(seed)
    w = {"synthetic": True, "held_out": [{"id": i, "H0": "%.2f" % (truth + s * rng.gauss(0, 1)), "u_plus": "%.1f" % s, "u_minus": "%.1f" % s} for i, s in zip(ids, SIZES["remembered"])]}
    json.dump(w, open(os.path.join(out, "synthetic-%s.json" % name), "w"), indent=1)
    subprocess.run([sys.executable, "-I", os.path.join(here, "..", "score.py"), cal_path, os.path.join(out, "synthetic-%s.json" % name),
                    os.path.join(out, "synthetic-%s-score.json" % name)], check=True, stdout=subprocess.DEVNULL)
sets, table = 20000, {}
for sname, size in SIZES.items():
    table[sname] = {}
    for n, truth in enumerate((C["ruler"][0], 69.0, 70.2, 71.5, C["ladder"][0], 75.0)):
        rng, tally = random.Random(6000 + 10 * list(SIZES).index(sname) + n), {}
        for _ in range(sets):
            v = verdict([truth + s * rng.gauss(0, 1) for s in size], size)
            tally[v] = tally.get(v, 0) + 1
        table[sname]["%.2f" % truth] = {k: tally.get(k, 0) / sets for k in ("PASS", "UNRESOLVED", "FAIL, ladder transfers", "FAIL, neither")}
json.dump({"study": "PROBE-0020 coverage of the decision rule", "synthetic": True, "sets_per_point": sets, "family_limit_99": LIMIT, "pooled_limit_99": Z2,
           "uncertainty_sizes": SIZES, "calibrations": C, "share_of_verdicts_by_true_H0": table}, open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
for sname, t in table.items():
    print(sname)
    for k, v in t.items():
        print("  ", k, {a: round(b, 3) for a, b in v.items()})
