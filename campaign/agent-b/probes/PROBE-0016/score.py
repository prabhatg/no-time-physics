"""Agent B · PROBE-0016 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": "PTB-17", "k": "1.380....", "u": "0.000...."}, ...]}, k and u in 1e-23 J/K as
printed.  For each held-out determination z = (k - k_calibration) / sqrt(u^2 + u_calibration^2).  The decision uses the
largest |z| over the registered held-out determinations against the two-sided family-wise 99% limit for that many,
which holds whatever the correlation between them.  Also reported, not part of the decision: the differences in parts
per million, the inverse-variance mean of each class, and the acoustic controls against the calibration with the
published correlation coefficients (those rows were read before the freeze).
"""
import json, sys
from decimal import Decimal as D
from statistics import NormalDist

cal, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
PPM = 1e6 / 1.380649
kc, uc = D(cal["calibration"]["k"]), D(cal["calibration"]["u"])
registered = [s["id"] for s in cal["held_out_sources"]]
klass = {s["id"]: s["class"] for s in cal["held_out_sources"]}
got = {h["id"]: h for h in readings["held_out"]}
assert set(got) <= set(registered), "a reading is not in the register"
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(registered))
rows = {}
for i in registered:
    if i in got:
        k, u = D(got[i]["k"]), D(got[i]["u"])
        comb = float((u * u + uc * uc).sqrt())
        rows[i] = {"class": klass[i], "difference_ppm": float(k - kc) * PPM, "u_ppm": float(u) * PPM, "combined_u_ppm": comb * PPM, "z": float(k - kc) / comb}
controls = {}
for c in cal["acoustic_controls"]:
    k, u, r = D(c["k"]), D(c["u"]), D(c["r_with_calibration"])
    comb = float((u * u + uc * uc - 2 * r * u * uc).sqrt())
    controls[c["id"]] = {"difference_ppm": float(k - kc) * PPM, "combined_u_ppm": comb * PPM, "z": float(k - kc) / comb}
LIMIT_C = NormalDist().inv_cdf(1 - 0.005 / len(controls))


def pooled(ids):
    w = [1 / rows[i]["u_ppm"] ** 2 for i in ids]
    mean = sum(wi * rows[i]["difference_ppm"] for wi, i in zip(w, ids)) / sum(w)
    sd = (sum(w) ** -1 + (float(uc) * PPM) ** 2) ** 0.5
    return {"determinations": len(ids), "mean_difference_ppm": mean, "sd_ppm": sd, "z": mean / sd}


classes = {c: pooled([i for i in rows if rows[i]["class"] == c]) for c in sorted({r["class"] for r in rows.values()})}
missing = [i for i in registered if i not in rows]
beyond = [i for i in registered if i in rows and abs(rows[i]["z"]) > LIMIT]
verdict = ("UNRESOLVED-INCOMPLETE: a registered determination was not found" if missing else
           "FAIL-TRANSFER: the acoustic value does not predict every dielectric and noise reading at the stated uncertainties" if beyond else
           "PASS: the acoustic value predicts every dielectric and noise reading at the stated uncertainties")
out = {"lane": "PROBE-0016", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(readings.get("synthetic", False)),
       "units": "parts per million of 1.380649e-23 J/K", "family_limit_99": LIMIT, "missing_ids": missing, "held_out": rows,
       "decision": {"largest_abs_z": max(abs(r["z"]) for r in rows.values()), "largest_id": max(rows, key=lambda i: abs(rows[i]["z"])), "beyond_family_limit": beyond,
                    "beyond_2.576": [i for i in registered if i in rows and abs(rows[i]["z"]) > 2.576]},
       "class_means_not_in_the_decision": classes,
       "acoustic_controls_read_before_the_freeze": {"family_limit_99": LIMIT_C, "rows": controls, "beyond_family_limit": [i for i, c in controls.items() if abs(c["z"]) > LIMIT_C]},
       "verdict": verdict}
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(verdict)
