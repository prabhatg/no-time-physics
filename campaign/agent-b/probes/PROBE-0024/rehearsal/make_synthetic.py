"""Agent B · PROBE-0024 · synthetic rehearsal and coverage study.  Standard library only.  No published value is used.

Usage: python3 make_synthetic.py ../inputs/register.json OUT_DIR

Synthetic uncertainties are round numbers of the order Agent B remembers; they are not transcribed.
Worlds (seed 24001 + index): special-relativity (epsilon = 0), alpha-hat = 1e-7, no-dilation (epsilon = beta^2),
two-unread (the first world with two readings left out).
Coverage (seed 24100), 20,000 draws each: epsilon = 0; alpha-hat = 1e-8, 3e-8 and 1e-7.
"""
import json, math, os, random, subprocess, sys
from statistics import NormalDist

reg, out = json.load(open(sys.argv[1])), sys.argv[2]
U = {"TSR-2003": 2e-9, "TSR-2007-SLOW": 1e-9, "TSR-2007-FAST": 7e-10, "ESR-2009": 2e-8, "ESR-2014": 2.3e-9}
SRC = {s["id"]: s for s in reg["held_out_sources"]}
assert set(U) == set(SRC)


def world(ah, rng, nodil=False):
    return [{"id": i, "epsilon": repr(rng.gauss(s["beta_nominal"] ** 2 if nodil else 2 * ah * s["beta_nominal"] ** 2, U[i])), "u": repr(U[i]), "beta": repr(s["beta_nominal"]),
             "u_kind": "synthetic", "source": "synthetic", "secondary": False} for i, s in SRC.items()]


os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
for k, (name, ah, nd) in enumerate((("special-relativity", 0.0, False), ("alpha-hat-1e-7", 1e-7, False), ("no-dilation", 0.0, True), ("two-unread", 0.0, False))):
    rows = world(ah, random.Random(24001 + k), nd)
    if name == "two-unread":
        rows = [r for r in rows if r["id"] not in ("TSR-2003", "ESR-2009")]
    path = os.path.join(out, "synthetic-%s.json" % name)
    json.dump({"synthetic": True, "world": name, "held_out": rows}, open(path, "w"), indent=1)
    open(path, "a").write("\n")
    subprocess.run([sys.executable, os.path.join(here, "..", "score.py"), sys.argv[1], path, path.replace(".json", "-score.json")], check=True, stdout=subprocess.DEVNULL)

lim, rng, cov, N = NormalDist().inv_cdf(1 - 0.005 / 5), random.Random(24100), {}, 20000
ids = list(SRC)
cal, held = "TSR-2007-FAST", reg["rivals"]["R1_alpha_hat"]["held_out"]
for ah in (0.0, 1e-8, 3e-8, 1e-7):
    fail, tally, first = 0, {}, {}
    for _ in range(N):
        e = {r["id"]: float(r["epsilon"]) for r in world(ah, rng)}
        bad = [i for i in ids if abs(e[i] / U[i]) > lim]
        fail += bool(bad)
        for i in bad:
            first[i] = first.get(i, 0) + 1
        bc2 = SRC[cal]["beta_nominal"] ** 2
        m = [SRC[i]["beta_nominal"] ** 2 / bc2 for i in held]
        d = [U[i] ** 2 for i in held]
        r = [e[i] - e[cal] * mi for i, mi in zip(held, m)]
        s = 1 + U[cal] ** 2 * sum(mi * mi / di for mi, di in zip(m, d))
        q = sum(ri * ri / di for ri, di in zip(r, d)) - U[cal] ** 2 * sum(mi * ri / di for mi, ri, di in zip(m, r, d)) ** 2 / s
        D = -0.5 * sum((e[i] / U[i]) ** 2 for i in held) + 0.5 * (math.log(s) + q)
        k = "favoured" if D < -math.log(100) else "disfavoured" if D > math.log(100) else "not_separated"
        tally[k] = tally.get(k, 0) + 1
    cov["alpha-hat = %g" % ah] = {"draws": N, "candidate_fail_transfer_rate": fail / N, "R1_standing": {k: v / N for k, v in sorted(tally.items())},
                                  "share_of_draws_each_reading_is_beyond": {i: n / N for i, n in sorted(first.items())}}
json.dump({"lane": "PROBE-0024", "agent": "B", "kind": "coverage study on synthetic readings; no published value", "family_limit_for_five": lim, "synthetic_uncertainties": U, "worlds": cov},
          open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
open(os.path.join(out, "coverage-study.json"), "a").write("\n")
for k, c in cov.items():
    print("%-18s candidate fails %.4f | R1 %s | beyond %s" % (k, c["candidate_fail_transfer_rate"], c["R1_standing"], {i: round(v, 3) for i, v in c["share_of_draws_each_reading_is_beyond"].items() if v > 0.01}))
