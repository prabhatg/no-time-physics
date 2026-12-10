"""Agent B · PROBE-0015 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": ..., "value_fm": "0.xxxx", "components_fm": ["stat", "sys", ...]} or with
"u_total_fm" where the paper gives only a total, ...]}.  Values are decimal strings as printed.

For each held-out source and for each of the two calibrations (candidate: muonic hydrogen 2013; rival: CODATA 2010):
z = (reading - calibration) / sqrt(u_reading^2 + u_calibration^2).  The decision uses the largest |z| over the
registered sources against the two-sided family-wise 99% limit for that many sources, which holds whatever the
correlation between sources.  Also reported, not part of the decision: inverse-variance means by class with the
chi-square about each mean, the same means with the uncertainty scaled by the Birge ratio when it exceeds one, the
difference between the spectroscopy and scattering means, and the chi-square of all sources about each calibration.
"""
import json, sys
from statistics import NormalDist

cal, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
registered = [s["id"] for s in cal["held_out_sources"]]
klass = {s["id"]: s["class"] for s in cal["held_out_sources"]}
got = {h["id"]: h for h in readings["held_out"]}
assert set(got) <= set(registered), "a reading is not in the register"
n = len(registered)
LIMIT = NormalDist().inv_cdf(1 - 0.005 / n)
rows = {}
for i in registered:
    if i not in got:
        continue
    h = got[i]
    u = float(h["u_total_fm"]) if "u_total_fm" in h else sum(float(c) ** 2 for c in h["components_fm"]) ** 0.5
    rows[i] = {"class": klass[i], "value_fm": float(h["value_fm"]), "u_fm": u}
for name in ("candidate", "rival"):
    c, uc = float(cal[name]["value_fm"]), float(cal[name]["u_fm"])
    for i, r in rows.items():
        r["z_" + name] = (r["value_fm"] - c) / (r["u_fm"] ** 2 + uc ** 2) ** 0.5


def pooled(ids):
    w = [1 / rows[i]["u_fm"] ** 2 for i in ids]
    mean = sum(wi * rows[i]["value_fm"] for wi, i in zip(w, ids)) / sum(w)
    sd = sum(w) ** -0.5
    chi2 = sum(wi * (rows[i]["value_fm"] - mean) ** 2 for wi, i in zip(w, ids))
    birge = (chi2 / (len(ids) - 1)) ** 0.5 if len(ids) > 1 else 1.0
    out = {"sources": len(ids), "mean_fm": mean, "sd_fm": sd, "chi2_about_mean": chi2, "degrees_of_freedom": len(ids) - 1, "birge_ratio": birge, "sd_scaled_fm": sd * max(1.0, birge)}
    for name in ("candidate", "rival"):
        c, uc = float(cal[name]["value_fm"]), float(cal[name]["u_fm"])
        out["z_" + name] = (mean - c) / (sd ** 2 + uc ** 2) ** 0.5
        out["z_" + name + "_scaled"] = (mean - c) / (out["sd_scaled_fm"] ** 2 + uc ** 2) ** 0.5
    return out


summary = {}
for name in ("candidate", "rival"):
    z = {i: r["z_" + name] for i, r in rows.items()}
    summary[name] = {"largest_abs_z": max(abs(v) for v in z.values()), "largest_id": max(z, key=lambda k: abs(z[k])),
                     "beyond_family_limit": [i for i in registered if i in z and abs(z[i]) > LIMIT], "beyond_2.576": [i for i in registered if i in z and abs(z[i]) > 2.576],
                     "chi2_about_calibration": sum(v * v for v in z.values()), "all_inside": all(abs(v) <= LIMIT for v in z.values())}
spec, scat = [i for i in rows if rows[i]["class"] == "spectroscopy"], [i for i in rows if rows[i]["class"] == "scattering"]
pool = {"all": pooled(list(rows)), "spectroscopy": pooled(spec) if spec else None, "scattering": pooled(scat) if scat else None}
if spec and scat:
    d = pool["spectroscopy"]["mean_fm"] - pool["scattering"]["mean_fm"]
    pool["spectroscopy_minus_scattering"] = {"difference_fm": d, "z": d / (pool["spectroscopy"]["sd_fm"] ** 2 + pool["scattering"]["sd_fm"] ** 2) ** 0.5,
                                             "z_scaled": d / (pool["spectroscopy"]["sd_scaled_fm"] ** 2 + pool["scattering"]["sd_scaled_fm"] ** 2) ** 0.5}
missing = [i for i in registered if i not in rows]
c_ok, r_ok = summary["candidate"]["all_inside"], summary["rival"]["all_inside"]
verdict = ("UNRESOLVED-INCOMPLETE: fewer than six of the seven registered radii were found" if len(rows) < 6 else
           "FAIL-TRANSFER: the muonic radius does not predict every electron reading at the stated uncertainties" if not c_ok else
           "PASS: the muonic radius predicts every electron reading and the older recommended value does not" if not r_ok else
           "UNRESOLVED: both the muonic radius and the older recommended value predict every electron reading")
out = {"lane": "PROBE-0015", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(readings.get("synthetic", False)),
       "units": "femtometres", "family_limit_99": LIMIT, "registered_sources": n, "missing_ids": missing, "sources": rows, "decision": summary,
       "rival_fails_the_same_rule": not r_ok, "pooled_not_in_the_decision": pool, "verdict": verdict}
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(verdict)
