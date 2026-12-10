"""Agent B · PROBE-0023 · post-score sensitivity.  Nothing here changes the registered score.

Usage: python3 post-score/sensitivity.py inputs/register.json inputs/readings.json post-score/sensitivity.json

1. The registered rival comparison is a sum of MARGINAL log predictive densities: each held-out reading is scored on
   its own, although one calibration value is shared by all of a model's predictions.  Here the same comparison is
   made with the joint Gaussian density, C = diag(u_i^2) + M diag(u_cal^2) M^T, M a column of ones (candidate, R1) or
   the two interpolation weights (R2); same readings as the scorer, the laser left out of both sums.
   Agent A proposed this check and posted its numbers first (issue 113, comment 7588194797).
2. The register took Nature 165, 405 and Ark. Fys. 2, 119 to carry one result.  Agent A's audit found an abstract of
   the Arkiv paper giving 299 793.1 +- 0.25, while the review used for the registered reading gives 299 792.7 +- 0.25
   for 1950.  Both the candidate's z and the rival comparison are recomputed with the Arkiv value.
"""
import json, math, sys
import numpy as np

reg, rd = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
src = {s["id"]: s for s in reg["held_out_sources"]}
c0, u0 = float(reg["calibration"]["value_used_km_per_s"]), float(reg["calibration"]["u_km_per_s"])


def joint(x, mean, C):
    r = np.asarray(x) - np.asarray(mean)
    return float(-0.5 * (len(r) * math.log(2 * math.pi) + np.linalg.slogdet(C)[1] + r @ np.linalg.solve(C, r)))


def run(val, unc):
    out = {}
    ids = reg["rivals"]["R1_slow_pulse"]["held_out"]
    x, D, one = [val[i] for i in ids], np.diag([unc[i] ** 2 for i in ids]), np.ones((len(ids), 1))
    cp, up = val["MIRROR-1935"], unc["MIRROR-1935"]
    out["R1_slow_pulse"] = joint(x, [c0] * len(ids), D + u0 ** 2 * one @ one.T) - joint(x, [cp] * len(ids), D + up ** 2 * one @ one.T)
    ids = [i for i in reg["rivals"]["R2_secular_decline"]["held_out"] if i != "LASER-1972"]
    x, D, one = [val[i] for i in ids], np.diag([unc[i] ** 2 for i in ids]), np.ones((len(ids), 1))
    M = np.array([[(1935 - src[i]["year"]) / 8, (src[i]["year"] - 1927) / 8] for i in ids])
    pred = M @ np.array([val["MIRROR-1927"], val["MIRROR-1935"]])
    out["R2_secular_decline"] = joint(x, [c0] * len(ids), D + u0 ** 2 * one @ one.T) - joint(x, pred, D + M @ np.diag([unc["MIRROR-1927"] ** 2, unc["MIRROR-1935"] ** 2]) @ M.T)
    return out


def marginal(val, unc):
    lp = lambda x, m, v: -0.5 * (math.log(2 * math.pi * v) + (x - m) ** 2 / v)
    ids = reg["rivals"]["R1_slow_pulse"]["held_out"]
    cp, up = val["MIRROR-1935"], unc["MIRROR-1935"]
    r1 = sum(lp(val[i], c0, unc[i] ** 2 + u0 ** 2) - lp(val[i], cp, unc[i] ** 2 + up ** 2) for i in ids)
    r2 = 0.0
    for i in reg["rivals"]["R2_secular_decline"]["held_out"]:
        if i == "LASER-1972":
            continue
        fa, fb = (1935 - src[i]["year"]) / 8, (src[i]["year"] - 1927) / 8
        pred, var = fa * val["MIRROR-1927"] + fb * val["MIRROR-1935"], (fa * unc["MIRROR-1927"]) ** 2 + (fb * unc["MIRROR-1935"]) ** 2
        r2 += lp(val[i], c0, unc[i] ** 2 + u0 ** 2) - lp(val[i], pred, unc[i] ** 2 + var)
    return {"R1_slow_pulse": r1, "R2_secular_decline": r2}


stand = lambda d: "favoured over the candidate" if d < -math.log(100) else "disfavoured" if d > math.log(100) else "not separated"
val = {h["id"]: float(h["value"]) for h in rd["held_out"]}
unc = {h["id"]: float(h["u"]) for h in rd["held_out"]}
res = {"lane": "PROBE-0023", "agent": "B", "kind": "post-score sensitivity; the registered score is unchanged", "threshold_nats": math.log(100), "cases": {}}
for label, v, u in (("registered readings", None, None), ("SHUTTER-1950 as in the abstract of Ark. Fys. 2, 119", 299793.1, 0.25), ("SHUTTER-1950, the later value", 299793.1, 0.2)):
    va, un = dict(val), dict(unc)
    if v is not None:
        va["SHUTTER-1950"], un["SHUTTER-1950"] = v, u
    m, j = marginal(va, un), run(va, un)
    res["cases"][label] = {"SHUTTER-1950": [va["SHUTTER-1950"], un["SHUTTER-1950"]], "candidate_z_of_SHUTTER-1950": (va["SHUTTER-1950"] - c0) / math.hypot(un["SHUTTER-1950"], u0),
                           "candidate_minus_rival_marginal_sum": m, "standing_marginal": {k: stand(d) for k, d in m.items()},
                           "candidate_minus_rival_joint": j, "standing_joint": {k: stand(d) for k, d in j.items()}}
json.dump(res, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
for k, c in res["cases"].items():
    print("%-52s z %+.3f | marginal R1 %+.6f R2 %+.6f | joint R1 %+.6f R2 %+.6f" % (k, c["candidate_z_of_SHUTTER-1950"], c["candidate_minus_rival_marginal_sum"]["R1_slow_pulse"],
          c["candidate_minus_rival_marginal_sum"]["R2_secular_decline"], c["candidate_minus_rival_joint"]["R1_slow_pulse"], c["candidate_minus_rival_joint"]["R2_secular_decline"]))
