"""Agent B · PROBE-0011 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"held_out": [reading, ...], "reported_not_scored": [reading, ...]}.  A reading has "id",
"shared_group" (readings with the same non-empty group share their systematic uncertainty in the second treatment)
and either
  "eps", and "eps_total" or "eps_stat" with "eps_sys" or "eps_sys_plus"/"eps_sys_minus"      (the paper's own value)
or
  "dt_ns", "stat_ns", "sys_ns" or "sys_plus_ns"/"sys_minus_ns", and "baseline_m"              (converted with c)
eps = (v - c)/c; positive = neutrinos arrive earlier than light would.  When a paper gives both, "eps" is used.
A reading above a forecast is compared with its minus-side systematic, a reading below with its plus-side.

Decision statistic: the inverse-variance mean of the held-out readings minus the forecast, divided by its standard
deviation, against 2.576.  The standard deviation is computed with the systematics of grouped readings fully shared,
which is the largest it can be for any correlation between none and full, so the 99% coverage holds whatever the
true sharing is.  The value with independent systematics is reported as the tightest tolerance the readings could
support, and enters no decision.  The candidate must also have no single reading beyond the family-wise 99% limit.
"""
import json, math, sys
from statistics import NormalDist

C = 299792458.0
Z99 = 2.5758293035489004


def normal(r):
    if "eps" in r:
        e, st = r["eps"], r.get("eps_stat", r.get("eps_total", 0.0))
        sp, sm = r.get("eps_sys_plus", r.get("eps_sys", 0.0)), r.get("eps_sys_minus", r.get("eps_sys", 0.0))
    else:
        k = C / r["baseline_m"] * 1e-9
        e, st = r["dt_ns"] * k, r["stat_ns"] * k
        sp, sm = r.get("sys_plus_ns", r.get("sys_ns", 0.0)) * k, r.get("sys_minus_ns", r.get("sys_ns", 0.0)) * k
    return {"id": r["id"], "group": r.get("shared_group", ""), "eps": e, "stat": st, "sys_plus": sp, "sys_minus": sm}


def weights(rs, sys_of):
    w = [1 / (r["stat"] ** 2 + s ** 2) for r, s in zip(rs, sys_of)]
    return [x / sum(w) for x in w]


def test(rs, forecast, common=0.0):
    """Pooled held-out mean against one forecast value.  The mean is the inverse-variance mean with each reading's
    own statistical and systematic uncertainty.  Its standard deviation is computed twice: with the systematics of
    grouped readings independent, and with them fully shared.  `common` is the forecast's own standard deviation."""
    resid = [r["eps"] - forecast for r in rs]
    sys_of = [r["sys_minus"] if d > 0 else r["sys_plus"] for r, d in zip(rs, resid)]
    w = weights(rs, sys_of)
    mean = sum(a * d for a, d in zip(w, resid))
    out = {"forecast": forecast, "forecast_sd": common, "pooled_residual": mean, "z_limit": Z99}
    for name, shared in (("independent", False), ("shared", True)):
        var = sum((a * r["stat"]) ** 2 for a, r in zip(w, rs)) + common ** 2
        for g in sorted({r["group"] for r in rs}):
            part = [a * s for a, r, s in zip(w, rs, sys_of) if r["group"] == g]
            var += sum(part) ** 2 if (shared and g) else sum(x * x for x in part)
        out[name] = {"sd": math.sqrt(var), "z": mean / math.sqrt(var), "inside": abs(mean) / math.sqrt(var) <= Z99}
    each = {r["id"]: d / math.sqrt(r["stat"] ** 2 + s ** 2 + common ** 2) for r, d, s in zip(rs, resid, sys_of)}
    limit = NormalDist().inv_cdf(1 - 0.005 / len(rs))
    out["each"] = {"z": each, "family_limit_99": limit, "largest": max(abs(z) for z in each.values()), "all_inside": max(abs(z) for z in each.values()) <= limit}
    out["scatter_independent"] = {"Q": sum(z * z for z in each.values()), "dof": len(rs), "note": "reported; not in the verdict"}
    return out


def weighted_mean(rs):
    w = [1 / (r["stat"] ** 2 + ((r["sys_plus"] + r["sys_minus"]) / 2) ** 2) for r in rs]
    m = sum(a * r["eps"] for a, r in zip(w, rs)) / sum(w)
    return m, 1 / math.sqrt(sum(w)), sum(a * (r["eps"] - m) ** 2 for a, r in zip(w, rs))


def score(cal_file, readings):
    cal = [normal(r) for r in cal_file["calibration"]]
    seen = {r["id"]: normal(r) for r in cal_file["seen_not_scored"]}
    held = [normal(r) for r in readings["held_out"]]
    m, sd, chi2_cal = weighted_mean(cal)
    first = seen["OPERA-2011-first-version"]
    z0 = first["eps"] / math.sqrt(first["stat"] ** 2 + first["sys_minus"] ** 2)
    out = {"lane": "PROBE-0011", "agent": "B", "kind": "retrospective comparison of published measurements",
           "units": "eps = (v - c)/c, dimensionless; positive = neutrinos early", "synthetic": bool(readings.get("synthetic")),
           "calibration": {"rival_eps": m, "rival_sd": sd, "consistency_chi2_1dof": chi2_cal, "readings": [r["id"] for r in cal]},
           "held_out": held, "n_held_out": len(held),
           "K0_statistic_not_silent": {"reading": "OPERA-2011-first-version", "z_against_candidate": z0, "outside": abs(z0) > Z99}}
    if not held:
        return out
    complete = len(held) >= 5 and any(not r["group"] for r in held)
    cand, rival = test(held, 0.0), test(held, m, sd)
    out["candidate_one_speed"], out["rival_carrier_offset"] = cand, rival
    out["pooled_held_out"] = {"eps": cand["pooled_residual"], "sd_shared_used_for_decisions": cand["shared"]["sd"], "sd_independent_reported": cand["independent"]["sd"]}
    minos = [r for r in cal if r["id"] == "MINOS-2007"]
    if minos:
        out["reported_rival_MINOS_2007_alone"] = test(held, minos[0]["eps"], minos[0]["stat"])
    out["reported_not_scored"] = []
    for r in readings.get("reported_not_scored", []):
        n = normal(r)
        out["reported_not_scored"].append(dict(n, z_against_candidate=n["eps"] / math.sqrt(n["stat"] ** 2 + (n["sys_minus"] if n["eps"] > 0 else n["sys_plus"]) ** 2)))
    k0 = out["K0_statistic_not_silent"]["outside"]
    k1 = cand["shared"]["inside"] and cand["each"]["all_inside"]
    k2 = not rival["shared"]["inside"]
    out["checks"] = {"K0_statistic_not_silent_on_seen_2011_reading": k0, "K1_candidate_pooled_inside_and_no_single_reading_outside": k1,
                     "K2_rival_pooled_outside": k2, "complete_at_least_five_readings_with_one_outside_gran_sasso": complete}
    if not complete:
        out["verdict"] = "UNRESOLVED-INCOMPLETE: fewer than five held-out readings, or none from outside Gran Sasso"
    elif k0 and k1 and k2:
        out["verdict"] = "PASS: the later readings keep the speed of light and exclude the offset calibrated in 2011"
    elif not cand["shared"]["inside"]:
        out["verdict"] = "FAIL-TRANSFER: the later readings exclude one invariant speed"
    else:
        out["verdict"] = "UNRESOLVED: the later readings do not separate one invariant speed from the 2011 offset"
    return out


if __name__ == "__main__":
    result = score(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
    json.dump(result, open(sys.argv[3], "w"), indent=1, sort_keys=True, allow_nan=False)
    open(sys.argv[3], "a").write("\n")
    print(result.get("verdict", "no held-out readings"))
