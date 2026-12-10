"""Agent B · PROBE-0023 · synthetic rehearsal and coverage study.  Standard library only.  No published value is used.

Usage: python3 make_synthetic.py ../inputs/register.json OUT_DIR

Synthetic uncertainties are round numbers of the order Agent B remembers for each paper; they are not transcribed.
Worlds (seed 23001 + index):
  one-speed       every instrument reads the calibration plus its own noise
  slow-pulse      timed pulses read 17 km/s low; everything else reads the calibration
  cavity-bias     both cavities read 3 km/s low
  three-unread    the one-speed world with three readings left out
Coverage (seed 23100): 20,000 draws of each of the first three worlds, and of a slow-pulse world at 2 km/s.
"""
import json, os, random, subprocess, sys

reg, out = json.load(open(sys.argv[1])), sys.argv[2]
c0, u0 = float(reg["calibration"]["value_used_km_per_s"]), float(reg["calibration"]["u_km_per_s"])
U = {"UNITS-1907": 30.0, "MIRROR-1927": 4.0, "MIRROR-1935": 11.0, "SHUTTER-1941": 14.0, "SHUTTER-1950": 0.3, "RADIO-1949": 2.4,
     "CAVITY-1950-NPL": 3.0, "CAVITY-1950-STANFORD": 0.4, "BANDS-1955": 6.0, "INTERFEROMETER-1958": 0.1}
SRC = {s["id"]: s for s in reg["held_out_sources"]}
assert set(U) == set(SRC)


def world(kind, rng, shift=None):
    rows = []
    for i, s in SRC.items():
        mean = c0
        if kind == "slow-pulse" and s["pulse"]:
            mean -= 17.0 if shift is None else shift
        if kind == "cavity-bias" and s["class"] == "cavity resonator":
            mean -= 3.0
        rows.append({"id": i, "value": repr(round(rng.gauss(mean, U[i]), 3)), "u": repr(U[i]), "u_kind": "synthetic", "source": "synthetic", "secondary": False})
    return rows


os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
for k, kind in enumerate(("one-speed", "slow-pulse", "cavity-bias", "three-unread")):
    rng = random.Random(23001 + k)
    rows = world("one-speed" if kind == "three-unread" else kind, rng)
    if kind == "three-unread":
        rows = [r for r in rows if r["id"] not in ("UNITS-1907", "RADIO-1949", "BANDS-1955")]
    path = os.path.join(out, "synthetic-%s.json" % kind)
    json.dump({"synthetic": True, "world": kind, "held_out": rows}, open(path, "w"), indent=1)
    open(path, "a").write("\n")
    subprocess.run([sys.executable, os.path.join(here, "..", "score.py"), sys.argv[1], path, path.replace(".json", "-score.json")], check=True, stdout=subprocess.DEVNULL)

# coverage, re-implementing only the candidate's K1, the two rivals' limit tests and their standing
import math
from statistics import NormalDist


def lp(x, mean, var):
    return -0.5 * (math.log(2 * math.pi * var) + (x - mean) ** 2 / var)


def stand(d, tally):
    k = "favoured" if d < -math.log(100) else "disfavoured" if d > math.log(100) else "not_separated"
    tally[k] = tally.get(k, 0) + 1


lim10, lim4, lim9 = (NormalDist().inv_cdf(1 - 0.005 / n) for n in (10, 4, 9))
rng, cov, N = random.Random(23100), {}, 20000
for label, kind, shift in (("one-speed", "one-speed", None), ("slow-pulse, 17 km/s", "slow-pulse", 17.0), ("slow-pulse, 2 km/s", "slow-pulse", 2.0), ("cavity-bias, 3 km/s", "cavity-bias", None)):
    fail, r1, r2, first, s1, s2 = 0, 0, 0, {}, {}, {}
    for _ in range(N):
        v = {r["id"]: float(r["value"]) for r in world(kind, rng, shift)}
        z = {i: (v[i] - c0) / (U[i] ** 2 + u0 ** 2) ** 0.5 for i in v}
        bad = [i for i in z if abs(z[i]) > lim10]
        fail += bool(bad)
        for i in bad:
            first[i] = first.get(i, 0) + 1
        cp, up = v["MIRROR-1935"], U["MIRROR-1935"]
        h1 = reg["rivals"]["R1_slow_pulse"]["held_out"]
        r1 += all(abs((v[i] - cp) / (U[i] ** 2 + up ** 2) ** 0.5) <= lim4 for i in h1)
        stand(sum(lp(v[i], c0, U[i] ** 2 + u0 ** 2) - lp(v[i], cp, U[i] ** 2 + up ** 2) for i in h1), s1)
        ok, d2 = True, 0.0
        for i in reg["rivals"]["R2_secular_decline"]["held_out"]:
            t, x, u = (1972, c0, u0) if i == "LASER-1972" else (SRC[i]["year"], v[i], U[i])
            fa, fb = (1935 - t) / 8, (t - 1927) / 8
            pred, var = fa * v["MIRROR-1927"] + fb * v["MIRROR-1935"], (fa * U["MIRROR-1927"]) ** 2 + (fb * U["MIRROR-1935"]) ** 2
            ok &= abs((x - pred) / (u * u + var) ** 0.5) <= lim9
            if i != "LASER-1972":
                d2 += lp(x, c0, u * u + u0 * u0) - lp(x, pred, u * u + var)
        r2 += ok
        stand(d2, s2)
    cov[label] = {"draws": N, "candidate_fail_transfer_rate": fail / N, "R1_within_its_limit_rate": r1 / N, "R2_within_its_limit_rate": r2 / N,
                  "R1_standing": {k: n / N for k, n in sorted(s1.items())}, "R2_standing": {k: n / N for k, n in sorted(s2.items())},
                  "share_of_draws_each_reading_is_beyond": {i: n / N for i, n in sorted(first.items())}}
json.dump({"lane": "PROBE-0023", "agent": "B", "kind": "coverage study on synthetic readings; no published value", "family_limit_for_ten": lim10, "synthetic_uncertainties": U, "worlds": cov},
          open(os.path.join(out, "coverage-study.json"), "w"), indent=1)
open(os.path.join(out, "coverage-study.json"), "a").write("\n")
for k, c in cov.items():
    print("%-22s candidate fails %.4f | R1 within limit %.3f %s | R2 within limit %.3f %s" % (k, c["candidate_fail_transfer_rate"], c["R1_within_its_limit_rate"], c["R1_standing"], c["R2_within_its_limit_rate"], c["R2_standing"]))
