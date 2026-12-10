"""Agent B · PROBE-0023 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/register.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": "MIRROR-1927", "value": "299796", "u": "4", "u_kind": "...", "source": "...", "secondary": false}, ...]}
Values in km/s in vacuum.  A registered reading that is absent, or has no "u", is "not read" and stays in the denominator.

Candidate: one speed, the laser calibration c0 +- u0, for every instrument.
    z_i = (v_i - c0) / sqrt(u_i^2 + u0^2)
K1: every scored reading within the two-sided family-wise 99% limit for the TEN registered readings.
The candidate transfers if K1 holds and at least eight readings are scored.

Rival R1, slow pulse: timed pulses travel at the value of MIRROR-1935; everything else reads c0.  Its held-out
readings are the other four timed pulses, z = (v_i - v_1935) / sqrt(u_i^2 + u_1935^2), limit for four.
Rival R2, secular decline: the straight line in year of publication through MIRROR-1927 and MIRROR-1935, with the
two calibration uncertainties propagated; its held-out readings are every other registered reading and the laser
calibration itself, limit for nine.  A rival survives if all of its scored held-out readings are within its limit.
A rival can survive by being vague, so each rival is also given the sum of the log predictive densities (Gaussian,
natural log) of its held-out readings, next to the candidate's sum over the same readings: "candidate_minus_rival"
above zero favours the candidate.  The laser reading is left out of that sum, since it is the candidate's own calibration.
Standing of a rival, from that difference D: "favoured over the candidate" if D < -ln 100, "disfavoured" if D > +ln 100,
otherwise "not separated".  With calibration readings this uncertain the limit test almost never excludes a rival
(see the coverage study), so the standing is the comparison that carries information.

Verdict.  PASS: the candidate transfers (the output says which rivals survive).  FAIL-TRANSFER: at least one scored
reading is beyond the limit; the readings and their classes are named.  UNRESOLVED-INCOMPLETE: fewer than eight
readings scored and none beyond the limit.
Reported beside it, not part of it: chi-square and inverse-variance mean of the scored readings, the same by class,
the timed pulses against the rest, and the candidate's K1 with each reading left out in turn.
"""
import json, math, sys
from statistics import NormalDist

reg, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
src = {s["id"]: s for s in reg["held_out_sources"]}
got = {h["id"]: h for h in readings["held_out"]}
assert set(got) <= set(src), "a reading is not in the register"
c0, u0 = float(reg["calibration"]["value_used_km_per_s"]), float(reg["calibration"]["u_km_per_s"])
scored = [i for i in src if i in got and got[i].get("u") not in (None, "")]
val = {i: float(got[i]["value"]) for i in scored}
unc = {i: float(got[i]["u"]) for i in scored}


def logpdf(x, mean, var):
    return -0.5 * (math.log(2 * math.pi * var) + (x - mean) ** 2 / var)


def standing(d):
    return "favoured over the candidate" if d < -math.log(100) else "disfavoured" if d > math.log(100) else "not separated"


def limit(n):
    return NormalDist().inv_cdf(1 - 0.005 / n)


def pooled(ids, target, ut=0.0):
    if not ids:
        return None
    w = {i: unc[i] ** -2 for i in ids}
    mean, sd = sum(w[i] * val[i] for i in ids) / sum(w.values()), sum(w.values()) ** -0.5
    return {"n": len(ids), "mean": mean, "sd": sd, "z_against_target": (mean - target) / (sd * sd + ut * ut) ** 0.5,
            "chi2_against_target": sum((val[i] - target) ** 2 / (unc[i] ** 2 + ut * ut) for i in ids)}


LIM = limit(len(src))
z = {i: (val[i] - c0) / (unc[i] ** 2 + u0 ** 2) ** 0.5 for i in scored}
beyond = [i for i in scored if abs(z[i]) > LIM]
out = {"lane": "PROBE-0023", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(readings.get("synthetic", False)),
       "units": "km/s in vacuum", "calibration": {"value": c0, "u": u0}, "registered": len(src), "scored": len(scored),
       "not_read": [i for i in src if i not in scored], "family_limit_99_for_ten": LIM,
       "candidate": {"z": z, "largest_abs_z": max(map(abs, z.values())) if z else None, "beyond_limit": beyond,
                     "classes_beyond_limit": sorted({src[i]["class"] for i in beyond}), "K1_family": not beyond,
                     "transfers": bool(not beyond and len(scored) >= reg["minimum_scored_readings"])},
       "held_out": {i: {"value": val[i], "u": unc[i], "class": src[i]["class"], "year": src[i]["year"], "u_kind": got[i].get("u_kind"), "secondary": bool(got[i].get("secondary", False))} for i in scored}}

rivals = {}
r1 = reg["rivals"]["R1_slow_pulse"]
if r1["calibration"] in scored:
    cp, up = val[r1["calibration"]], unc[r1["calibration"]]
    ids = [i for i in r1["held_out"] if i in scored]
    zr = {i: (val[i] - cp) / (unc[i] ** 2 + up ** 2) ** 0.5 for i in ids}
    lim = limit(len(r1["held_out"]))
    lr = sum(logpdf(val[i], cp, unc[i] ** 2 + up ** 2) for i in ids)
    lc = sum(logpdf(val[i], c0, unc[i] ** 2 + u0 ** 2) for i in ids)
    rivals["R1_slow_pulse"] = {"pulse_speed": cp, "u": up, "pulse_minus_calibration": cp - c0, "z": zr, "limit": lim, "beyond_limit": [i for i in ids if abs(zr[i]) > lim],
                               "survives": bool(ids) and all(abs(v) <= lim for v in zr.values()),
                               "log_predictive_density": {"rival": lr, "candidate_same_readings": lc, "candidate_minus_rival": lc - lr}, "standing": standing(lc - lr)}
r2 = reg["rivals"]["R2_secular_decline"]
if all(i in scored for i in r2["calibration"]):
    a, b = r2["calibration"]
    ta, tb = src[a]["year"], src[b]["year"]
    slope = (val[b] - val[a]) / (tb - ta)
    pts = {i: (src[i]["year"], val[i], unc[i]) for i in r2["held_out"] if i in scored}
    if "LASER-1972" in r2["held_out"]:
        pts["LASER-1972"] = (reg["calibration"]["year"], c0, u0)
    zr, lr, lc = {}, 0.0, 0.0
    for i, (t, v, u) in pts.items():
        fa, fb = (tb - t) / (tb - ta), (t - ta) / (tb - ta)
        pred, var = fa * val[a] + fb * val[b], (fa * unc[a]) ** 2 + (fb * unc[b]) ** 2
        zr[i] = (v - pred) / (u * u + var) ** 0.5
        if i != "LASER-1972":
            lr, lc = lr + logpdf(v, pred, u * u + var), lc + logpdf(v, c0, u * u + u0 * u0)
    lim = limit(len(r2["held_out"]))
    rivals["R2_secular_decline"] = {"slope_km_per_s_per_year": slope, "slope_u": (unc[a] ** 2 + unc[b] ** 2) ** 0.5 / (tb - ta), "z": zr, "limit": lim,
                                    "beyond_limit": [i for i in zr if abs(zr[i]) > lim], "survives": bool(zr) and all(abs(v) <= lim for v in zr.values()),
                                    "log_predictive_density": {"rival": lr, "candidate_same_readings": lc, "candidate_minus_rival": lc - lr}, "standing": standing(lc - lr)}
out["rivals"] = rivals

classes = sorted({src[i]["class"] for i in scored})
pulses, rest = [i for i in scored if src[i]["pulse"]], [i for i in scored if not src[i]["pulse"]]
out["not_in_the_decision"] = {
    "all_scored": pooled(scored, c0, u0), "by_class": {c: pooled([i for i in scored if src[i]["class"] == c], c0, u0) for c in classes},
    "timed_pulses": pooled(pulses, c0, u0), "everything_else": pooled(rest, c0, u0),
    "leave_one_out": {d: {"largest_abs_z": max((abs(z[i]) for i in scored if i != d), default=None), "K1_family": all(abs(z[i]) <= LIM for i in scored if i != d)} for d in scored}}

tail = "; rivals: " + ("; ".join("%s %s%s" % (k.split("_")[0], v["standing"], "" if v["survives"] else " and excluded by its limit") for k, v in rivals.items()) if rivals else "not scored")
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
for i in scored:
    print("  %-22s %-24s %12.3f +- %-8.3f z %+6.2f" % (i, src[i]["class"], val[i], unc[i], z[i]))
for k, v in rivals.items():
    print("  %s: %s; %s; candidate minus rival %+.1f nats; %s" % (k, v["standing"], "within its limit" if v["survives"] else "excluded by its limit", v["log_predictive_density"]["candidate_minus_rival"], ", ".join("%s %+.2f" % (i, x) for i, x in v["z"].items())))
