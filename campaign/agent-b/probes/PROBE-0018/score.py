"""Agent B · PROBE-0018 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": "...", "delta": "-0.08", "u_plus": "0.09", "u_minus": "0.09"}, ...],
                 "rival_G": {"id": "EHT-M87-gas-2019", "delta": "...", "u_plus": "...", "u_minus": "..."},   optional
                 "secondary": [...same fields...]}                                                           optional

For a reading and a target value t, z(t) = (delta - t) / u, with u the lower uncertainty if delta > t and the upper one
if delta < t.  Against a band, t is the nearer edge and z = 0 inside it.

Decision.  The candidate says delta lies in its band for every object.  The largest |z| over the three held-out
readings is set against the two-sided family-wise 99% limit for three, which holds whatever their correlation.

Reported beside the decision.  Each rival's delta against the same three readings with the same limit: excluded if any
reading is beyond it.  The gas-dynamics mass of M87* against the candidate band.  Secondary readings against the band.
"""
import json, sys
from statistics import NormalDist

cal, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
reg = [s["id"] for s in cal["held_out_sources"]]
got = {h["id"]: h for h in readings["held_out"]}
assert set(got) <= set(reg), "a reading is not in the register"
LIMIT = NormalDist().inv_cdf(1 - 0.005 / len(reg))
LO, HI = cal["candidate"]["band"]


def z_point(h, t):
    d = float(h["delta"])
    return (d - t) / float(h["u_minus"] if d > t else h["u_plus"])


def z_band(h):
    d = float(h["delta"])
    return 0.0 if LO <= d <= HI else z_point(h, HI if d > HI else LO)


rows = {i: {"delta": float(got[i]["delta"]), "u_plus": float(got[i]["u_plus"]), "u_minus": float(got[i]["u_minus"]), "z_candidate": z_band(got[i])} for i in reg if i in got}
rivals = {}
for name, r in cal["rivals"].items():
    zs = {i: z_point(got[i], r["delta"]) for i in rows}
    rivals[name] = {"rule": r["rule"], "delta": r["delta"], "z": zs, "largest_abs_z": max(map(abs, zs.values())) if zs else None,
                    "excluded": any(abs(z) > LIMIT for z in zs.values())}
gas = None
if "rival_G" in readings:
    g = readings["rival_G"]
    gas = {"id": g["id"], "delta": float(g["delta"]), "u_plus": float(g["u_plus"]), "u_minus": float(g["u_minus"]), "z_against_band": z_band(g),
           "excluded_at_family_limit": abs(z_band(g)) > LIMIT, "beyond_2.576": abs(z_band(g)) > 2.576}
secondary = {h["id"]: {"delta": float(h["delta"]), "z_candidate": z_band(h)} for h in readings.get("secondary", [])}
missing = [i for i in reg if i not in rows]
beyond = [i for i in rows if abs(rows[i]["z_candidate"]) > LIMIT]
if missing:
    verdict = "UNRESOLVED-INCOMPLETE: a registered reading was not found"
elif beyond:
    verdict = "FAIL-TRANSFER: the orbital mass-to-distance ratio does not predict every shadow within the family-wise limit"
else:
    verdict = "PASS: the orbital mass-to-distance ratio predicts every shadow within the family-wise limit"
out = {"lane": "PROBE-0018", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(readings.get("synthetic", False)),
       "units": "dimensionless fractional deviation of the shadow diameter", "family_limit_99": LIMIT, "candidate_band": [LO, HI], "missing_ids": missing, "held_out": rows,
       "decision": {"largest_abs_z": max(abs(r["z_candidate"]) for r in rows.values()) if rows else None,
                    "largest_id": max(rows, key=lambda i: abs(rows[i]["z_candidate"])) if rows else None, "beyond_family_limit": beyond},
       "not_in_the_decision": {"rivals": rivals, "gas_dynamics_mass_of_M87": gas, "secondary": secondary},
       "verdict": verdict}
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(verdict)
