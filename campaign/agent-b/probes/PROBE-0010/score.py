"""Agent B · PROBE-0010 · registered scorer.  Python 3 standard library only.

Usage: python3 score.py inputs/calibration.json COMPARISONS.json OUT.json

COMPARISONS.json: {"comparisons": {name: {"u_kcrv_mg": x, "participants": {lab: {"method": "Kibble balance" | "XRCD" |
"joule balance", "deviation_mg": d, and either "u_result_mg": u or "u_deviation_mg": u'}}}}, "held_out": [names]}.
deviation = participant's assigned mass minus the key comparison reference value, mg at 1 kg.  The uncertainty of a
participant's own result is u_result when the report prints it, otherwise sqrt(u_deviation^2 + u_kcrv^2), which is
exact for a reference value that is the inverse-variance mean of independent results.
"""
import json, math, sys

Z99 = 2.575829
cal, comp = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
F, SF = cal["calibration"]["forecast_mass_kibble_minus_xrcd_mg_at_1kg"], cal["calibration"]["forecast_sd_mg"]


def kind_mean(parts, method, rho=0.0):
    rows = [(p["deviation_mg"], p.get("u_result_mg") or math.hypot(p["u_deviation_mg"], c["u_kcrv_mg"])) for p in parts.values() if p["method"] == method]
    if not rows:
        return None
    w = [1 / u ** 2 for _, u in rows]
    mean = sum(wi * d for wi, (d, _) in zip(w, rows)) / sum(w)
    var = 1 / sum(w)
    if rho and len(rows) > 1:                              # same weights, common correlation rho between the members
        var = sum(wi * wj * (1 if i == j else rho) * rows[i][1] * rows[j][1] for i, wi in enumerate(w) for j, wj in enumerate(w)) / sum(w) ** 2
    return {"mean_mg": mean, "sd_mg": math.sqrt(var), "members": len(rows)}


out = {"lane": "PROBE-0010", "agent": "B", "kind": "retrospective measurement comparison score", "unit": "mg at 1 kg; Kibble balances minus XRCD",
       "forecast_gap_mg": F, "forecast_sd_mg": SF, "comparisons": {}}
for name, c in comp["comparisons"].items():
    k, x, j = kind_mean(c["participants"], "Kibble balance"), kind_mean(c["participants"], "XRCD"), kind_mean(c["participants"], "joule balance")
    D, s = k["mean_mg"] - x["mean_mg"], math.hypot(k["sd_mg"], x["sd_mg"])
    xr = kind_mean(c["participants"], "XRCD", 0.5)
    row = {"kibble": k, "xrcd": x, "joule_balance": j, "D_mg": D, "sd_mg": s,
           "z_candidate_gap_persists": (D - F) / math.hypot(s, SF), "z_rival_one_kilogram": D / s,
           "with_correlation_0.5_between_xrcd_results": {"sd_mg": math.hypot(k["sd_mg"], xr["sd_mg"]), "z_rival_one_kilogram": D / math.hypot(k["sd_mg"], xr["sd_mg"])},
           "held_out": name in comp["held_out"]}
    row["candidate_inside"], row["rival_inside"] = abs(row["z_candidate_gap_persists"]) <= Z99, abs(row["z_rival_one_kilogram"]) <= Z99
    row["rival_z_squared_minus_candidate_z_squared"] = row["z_rival_one_kilogram"] ** 2 - row["z_candidate_gap_persists"] ** 2   # reported; positive favours the gap
    out["comparisons"][name] = row
held = [out["comparisons"][n] for n in comp["held_out"]]
out["checks"] = {"held_out_comparisons": len(held), "candidate_inside_in_all": all(r["candidate_inside"] for r in held), "rival_inside_in_all": all(r["rival_inside"] for r in held),
                 "candidate_outside_in_all": all(not r["candidate_inside"] for r in held), "rival_outside_in_all": all(not r["rival_inside"] for r in held),
                 "sign_of_D_positive_in_all": all(r["D_mg"] > 0 for r in held)}
k = out["checks"]
out["verdict"] = ("PASS: the 2017 gap between Kibble balances and silicon persists in the later kilogram comparisons" if k["candidate_inside_in_all"] and k["rival_outside_in_all"] else
                  "FAIL-TRANSFER: the later kilogram comparisons show one kilogram and exclude the 2017 gap" if k["rival_inside_in_all"] and k["candidate_outside_in_all"] else
                  "UNRESOLVED: the later kilogram comparisons do not separate the 2017 gap from none")
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(out["verdict"])
