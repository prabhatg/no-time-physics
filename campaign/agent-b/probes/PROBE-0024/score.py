"""Agent B · PROBE-0024 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/register.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": "ESR-2014", "epsilon": "1.5e-9", "u": "2.3e-9", "beta": "0.338", "u_kind": "...", "source": "...", "secondary": false}, ...]}
A registered reading that is absent, or has no "u", is "not read" and stays in the denominator of five.

Candidate: epsilon = 0 at every speed.  z_i = epsilon_i / u_i.  No speed enters.
K1: every scored reading within the two-sided family-wise 99% limit for the FIVE registered readings.
PASS: K1 holds and at least four readings are scored.  FAIL-TRANSFER: a scored reading beyond the limit (named).
UNRESOLVED-INCOMPLETE: fewer than four scored and none beyond.

Rival R0, no time dilation: epsilon = beta^2.  z = (epsilon_i - beta_i^2) / u_i.  It is "excluded" if any reading is
beyond the same limit.  A positive control: if R0 is not excluded while the candidate passes, the instrument is silent,
and the verdict says so.
Rival R1, coefficient off by alpha-hat: epsilon = 2 alpha-hat beta^2, alpha-hat from TSR-2007-FAST with its
uncertainty; held-out readings are the other four, prediction 2 alpha-hat beta_i^2.  One calibration is shared by all
of R1's predictions, so its predictive density is JOINT: C = diag(u_i^2) + u_c^2 m m^T, m_i = beta_i^2 / beta_c^2.
Standing of R1 from D = log density of the candidate minus log density of R1 on R1's held-out readings:
"favoured over the candidate" if D < -ln 100, "disfavoured" if D > +ln 100, else "not separated".  The marginal sum
is reported beside it.
Reported, in no decision: chi-square and weighted mean of all readings, each ring on its own, alpha-hat implied by
each reading (epsilon / 2 beta^2), and K1 with each reading left out.
"""
import json, math, sys
from statistics import NormalDist

reg, rd = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
src = {s["id"]: s for s in reg["held_out_sources"]}
got = {h["id"]: h for h in rd["held_out"]}
assert set(got) <= set(src), "a reading is not in the register"
scored = [i for i in src if i in got and got[i].get("u") not in (None, "")]
eps = {i: float(got[i]["epsilon"]) for i in scored}
unc = {i: float(got[i]["u"]) for i in scored}
beta = {i: float(got[i].get("beta", src[i]["beta_nominal"])) for i in scored}
LIM = NormalDist().inv_cdf(1 - 0.005 / len(src))
stand = lambda d: "favoured over the candidate" if d < -math.log(100) else "disfavoured" if d > math.log(100) else "not separated"


def joint(r, d, m, uc2):
    """log N(r; 0, diag(d) + uc2 m m^T) by the rank-one formulas"""
    s = 1 + uc2 * sum(mi * mi / di for mi, di in zip(m, d))
    q = sum(ri * ri / di for ri, di in zip(r, d)) - uc2 * sum(mi * ri / di for mi, ri, di in zip(m, r, d)) ** 2 / s
    return -0.5 * (len(r) * math.log(2 * math.pi) + sum(map(math.log, d)) + math.log(s) + q)


def pooled(ids):
    if not ids:
        return None
    w = {i: unc[i] ** -2 for i in ids}
    mean, sd = sum(w[i] * eps[i] for i in ids) / sum(w.values()), sum(w.values()) ** -0.5
    return {"n": len(ids), "mean": mean, "sd": sd, "z": mean / sd, "chi2_against_zero": sum((eps[i] / unc[i]) ** 2 for i in ids)}


z = {i: eps[i] / unc[i] for i in scored}
beyond = [i for i in scored if abs(z[i]) > LIM]
z0 = {i: (eps[i] - beta[i] ** 2) / unc[i] for i in scored}
out = {"lane": "PROBE-0024", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(rd.get("synthetic", False)),
       "observable": "epsilon = nu_a nu_p / (nu_1 nu_2) - 1", "registered": len(src), "scored": len(scored), "not_read": [i for i in src if i not in scored], "family_limit_99_for_five": LIM,
       "held_out": {i: {"epsilon": eps[i], "u": unc[i], "beta": beta[i], "ring": src[i]["ring"], "u_kind": got[i].get("u_kind"), "secondary": bool(got[i].get("secondary", False))} for i in scored},
       "candidate": {"z": z, "largest_abs_z": max(map(abs, z.values())) if z else None, "beyond_limit": beyond, "K1_family": not beyond,
                     "transfers": bool(not beyond and len(scored) >= reg["minimum_scored_readings"])},
       "rivals": {"R0_no_dilation": {"z": z0, "smallest_abs_z": min(map(abs, z0.values())) if z0 else None, "excluded": any(abs(v) > LIM for v in z0.values())}}}
cal = reg["rivals"]["R1_alpha_hat"]["calibration"]
if cal in scored:
    bc2 = beta[cal] ** 2
    ah, uah = eps[cal] / (2 * bc2), unc[cal] / (2 * bc2)
    ids = [i for i in reg["rivals"]["R1_alpha_hat"]["held_out"] if i in scored]
    m = [beta[i] ** 2 / bc2 for i in ids]
    pred = [eps[cal] * mi for mi in m]
    d = [unc[i] ** 2 for i in ids]
    zr = {i: (eps[i] - p) / (unc[i] ** 2 + (mi * unc[cal]) ** 2) ** 0.5 for i, p, mi in zip(ids, pred, m)}
    lc = joint([eps[i] for i in ids], d, [0.0] * len(ids), 0.0)
    lr = joint([eps[i] - p for i, p in zip(ids, pred)], d, m, unc[cal] ** 2)
    marg = sum(-0.5 * (math.log(2 * math.pi * unc[i] ** 2) + z[i] ** 2) for i in ids) - sum(-0.5 * (math.log(2 * math.pi * (unc[i] ** 2 + (mi * unc[cal]) ** 2)) + zr[i] ** 2) for i, mi in zip(ids, m))
    out["rivals"]["R1_alpha_hat"] = {"alpha_hat": ah, "u": uah, "predicted_epsilon": dict(zip(ids, pred)), "z_marginal": zr,
                                     "log_predictive_density_joint": {"candidate": lc, "rival": lr, "candidate_minus_rival": lc - lr}, "candidate_minus_rival_marginal_sum": marg,
                                     "standing": stand(lc - lr)}
rings = sorted({src[i]["ring"] for i in scored})
out["not_in_the_decision"] = {"all_scored": pooled(scored), "by_ring": {r: pooled([i for i in scored if src[i]["ring"] == r]) for r in rings},
                              "alpha_hat_implied_by_each_reading": {i: {"alpha_hat": eps[i] / (2 * beta[i] ** 2), "u": unc[i] / (2 * beta[i] ** 2)} for i in scored},
                              "leave_one_out": {x: {"largest_abs_z": max((abs(z[i]) for i in scored if i != x), default=None), "K1_family": all(abs(z[i]) <= LIM for i in scored if i != x)} for x in scored}}
r0 = out["rivals"]["R0_no_dilation"]
tail = "; no-dilation control %s" % ("excluded, smallest |z| %.3g" % r0["smallest_abs_z"] if r0["excluded"] else "NOT excluded" + (": the instrument is silent" if not beyond else ": the readings fit a clock that keeps its rest rate"))
if "R1_alpha_hat" in out["rivals"]:
    tail += "; alpha-hat rival %s (%+.1f nats)" % (out["rivals"]["R1_alpha_hat"]["standing"], out["rivals"]["R1_alpha_hat"]["log_predictive_density_joint"]["candidate_minus_rival"])
if beyond:
    verdict = "FAIL-TRANSFER: %d of %d scored readings beyond the family limit (%s)" % (len(beyond), len(scored), ", ".join("%s %+.2f" % (i, z[i]) for i in beyond)) + tail
elif len(scored) < reg["minimum_scored_readings"]:
    verdict = "UNRESOLVED-INCOMPLETE: %d of %d registered readings scored, none beyond the limit" % (len(scored), len(src)) + tail
else:
    verdict = "PASS: all %d scored readings within the family limit, largest |z| %.2f against %.3f" % (len(scored), max(map(abs, z.values())), LIM) + tail
out["verdict"] = verdict
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(verdict)
