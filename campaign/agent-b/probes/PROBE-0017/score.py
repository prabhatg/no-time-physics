"""Agent B · PROBE-0017 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": "...", "d": "2.2e-7", "u": "2.5e-7", "sign_known": true}, ...],
                 "secondary": [...same fields, optional...]}
d = beta(a) - beta(b) for the registered pair order, dimensionless; u its standard uncertainty.

Decision.  The candidate says d = 0 for every pair.  z = d / u for each held-out pair; the largest |z| is set against
the two-sided family-wise 99% limit for the eight registered pairs, which holds whatever the correlation between them.

Reported beside the decision, not part of it.  For each rival rule beta(i) = k * K(i): the coupling k and its
uncertainty from the calibration pair; the inverse-variance estimate of k from the held-out pairs whose sign is known
(readings treated as independent); how much narrower that is; whether the two edges of the calibration's 95% interval
are each beyond 2.576 held-out uncertainties; and the share of the held-out weight each pair carries.  Also the sum of
z squared with its 99% limit for independent readings.
"""
import json, sys
from statistics import NormalDist

cal, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
K = {k: v for k, v in cal["sensitivities"].items() if k != "source"}
reg = {s["id"]: s for s in cal["held_out_sources"]}
got = {h["id"]: h for h in readings["held_out"]}
assert set(got) <= set(reg), "a reading is not in the register"
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(reg))
CHI2_99 = {1: 6.635, 2: 9.210, 3: 11.345, 4: 13.277, 5: 15.086, 6: 16.812, 7: 18.475, 8: 20.090}
dK = lambda pair, c: K[pair[0]][c] - K[pair[1]][c]

rows = {}
for i, s in reg.items():
    if i in got:
        d, u = float(got[i]["d"]), float(got[i]["u"])
        rows[i] = {"pair": s["pair"], "d": d, "u": u, "z": abs(d) / u if not got[i].get("sign_known", True) else d / u,
                   "sign_known": bool(got[i].get("sign_known", True))}
secondary = {h["id"]: {"d": float(h["d"]), "u": float(h["u"]), "z": float(h["d"]) / float(h["u"])} for h in readings.get("secondary", [])}

cd, cu, cpair = float(cal["calibration"]["d"]), float(cal["calibration"]["u"]), cal["calibration"]["pair"]
rivals = {}
for name, r in cal["rivals"].items():
    c = r["coupling"]
    use = [i for i in rows if rows[i]["sign_known"] and dK(rows[i]["pair"], c) != 0]
    info = sum(dK(rows[i]["pair"], c) ** 2 / rows[i]["u"] ** 2 for i in use)
    out = {"rule": r["rule"], "held_out_pairs_used": use}
    if info > 0:
        kh = sum(dK(rows[i]["pair"], c) * rows[i]["d"] / rows[i]["u"] ** 2 for i in use) / info
        uh = info ** -0.5
        out.update({"k_held_out": kh, "u_held_out": uh, "z_held_out_against_zero": kh / uh, "abs_k_below_at_95": abs(kh) + 1.96 * uh,
                    "weight_share": {i: dK(rows[i]["pair"], c) ** 2 / rows[i]["u"] ** 2 / info for i in use}})
    span = dK(cpair, c)
    if span != 0:
        kc, uc = cd / span, cu / abs(span)
        out.update({"k_calibration": kc, "u_calibration": uc})
        if info > 0:
            edges = [kc - 1.96 * uc, kc + 1.96 * uc]
            ze = [(e - kh) / uh for e in edges]
            out.update({"times_narrower": uc / uh, "z_transfer": (kh - kc) / (uc * uc + uh * uh) ** 0.5, "calibration_95_edges": edges,
                        "edge_z": ze, "both_edges_excluded": all(abs(z) > 2.576 for z in ze)})
    else:
        out["calibration"] = "blind: the calibration pair has equal sensitivity, so every coupling passes it"
    rivals[name] = out

missing = [i for i in reg if i not in rows]
beyond = [i for i in rows if abs(rows[i]["z"]) > LIMIT]
if len(rows) < 6:
    verdict = "UNRESOLVED-INCOMPLETE: fewer than six of the eight registered pairs were found"
elif beyond:
    verdict = "FAIL-TRANSFER: at least one unlike pair changes its rate ratio with the solar potential beyond the family-wise limit"
else:
    verdict = "PASS: no registered pair changes its rate ratio with the solar potential beyond the family-wise limit"
chi2 = sum(r["z"] ** 2 for r in rows.values())
out = {"lane": "PROBE-0017", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(readings.get("synthetic", False)),
       "units": "dimensionless coefficient of dU/c^2 in the fractional frequency ratio", "family_limit_99": LIMIT, "missing_ids": missing,
       "calibration": {"id": cal["calibration"]["id"], "d": cd, "u": cu, "z": cd / cu}, "held_out": rows,
       "decision": {"largest_abs_z": max(abs(r["z"]) for r in rows.values()) if rows else None,
                    "largest_id": max(rows, key=lambda i: abs(rows[i]["z"])) if rows else None, "beyond_family_limit": beyond,
                    "beyond_2.576": [i for i in rows if abs(rows[i]["z"]) > 2.576]},
       "not_in_the_decision": {"sum_z_squared": chi2, "pairs": len(rows), "limit_99_if_independent": CHI2_99.get(len(rows)),
                               "rivals": rivals, "secondary": secondary},
       "verdict": verdict}
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(verdict)
