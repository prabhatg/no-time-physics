"""Agent B · independent evaluation of Agent A's frozen LAW-0026 v2 forecast on the held records.

Usage: python3 -I evaluate.py FORECAST.json HELD.json EVENTS.tsv.gz CODES.json B_FORECAST.json OUT.json
FORECAST.json must be the bytes of v2/forecast.json at Agent A's freeze commit.  Shares no code with Agent A's
score.py, which Agent B has not run.  Rule as frozen in Agent A's v2/DECISION.md: for each named model,
Q = (y - mean)^T V^-1 (y - mean) on thirteen coordinates against 27.688249610457; nine controls, each
|z| <= 3.260767488421.  The code lengths are recounted here from the ordered events with Agent B's coder.
"""
import gzip, hashlib, json, sys
import numpy as np

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
import codes

fc_bytes = open(sys.argv[1], "rb").read()
fc, held, code, bf = json.loads(fc_bytes), json.load(open(sys.argv[2])), json.load(open(sys.argv[4])), json.load(open(sys.argv[5]))
raw = gzip.decompress(open(sys.argv[3], "rb").read())
LIMIT, CONTROL_LIMIT = 27.688249610457, 3.260767488421
T = ("early", "late", "missing")
names = ["%s_%s" % (a, b) for a in T for b in T]
p = held["primary"]
N = p["issued"]
# recount the primary cohort and both code lengths from the ordered events
lines = {l.split(b"\t")[0].decode(): l.split(b"\t")[1:] for l in raw.split(b"\n") if l}
ix = {69: 0, 76: 1, 63: 2}
b5, b6, sp, ru = lines["primary"]
cells = [ix[a] * 3 + ix[b] for a, b in zip(b5, b6)]
recount = {nm: cells.count(i) for i, nm in enumerate(names)}
plus = {nm: sum(1 for c, s in zip(cells, sp) if c == i and s == 43) for i, nm in enumerate(names)}
minus = {nm: sum(1 for c, s in zip(cells, sp) if c == i and s == 45) for i, nm in enumerate(names)}
bits_joint = len(codes.encode([(0, c) for c in cells], [code["joint_code"]]))
s5, s6 = lines["control/reset_separate_codes"][:2]
bits_sep = len(codes.encode([x for a, b in zip(s5, s6) for x in ((0, ix[a]), (1, ix[b]))], [code["fifth_code"], code["sixth_code"]]))
out = {"study": "LAW-0026 v2", "who": "Agent B, independent evaluator", "forecast_sha256": hashlib.sha256(fc_bytes).hexdigest(),
       "events_uncompressed_sha256": hashlib.sha256(raw).hexdigest(),
       "integrity": {"events_lines": len(lines), "issued_in_events": sum(len(v[0]) for v in lines.values()),
                     "primary_counts_match_summary": recount == p["joint_counts"], "spin_plus_match": plus == p["spin_plus"], "spin_minus_match": minus == p["spin_minus"],
                     "joint_code_bits_recounted": bits_joint, "joint_code_bits_match": bits_joint == p["reset_joint_code"]["code_length_bits"],
                     "separate_code_bits_recounted": bits_sep, "separate_code_bits_match": bits_sep == held["reset_separate_codes"]["code_length_bits"]}}
y = [p["joint_counts"][nm] / N for nm in names[:8]] + [(p["spin_plus"][nm] - p["spin_minus"][nm]) / N for nm in ("early_early", "early_late", "late_early", "late_late")]
y.append(p["reset_joint_code"]["calorimeter_kBT_per_issue"])
y = np.array(y)
out["labels"], out["observed"] = fc["labels"], y.tolist()
rc = held["ruler_control"]
ctl = {k: (v["plus"] - v["minus"]) / v["issued"] for k, v in held["spin_controls"].items()}
ctl.update(separate_heat=held["reset_separate_codes"]["calorimeter_kBT_per_issue"], ruler_mean=rc["mean_m"], ruler_missing=rc["missing"] / rc["issued"],
           spin_missing=sum(p["spin_missing"].values()) / N)
out["controls_observed"] = ctl
out["models"] = {}
for name, m in fc["models"].items():
    mu, V = np.array(m["mean"]), np.array(m["cov"])
    d = y - mu
    s = np.sqrt(np.diag(V))
    L = np.linalg.cholesky(V / np.outer(s, s))
    z = np.linalg.solve(L, d / s)
    Q = float(z @ z)
    Vp, dp = V[:8, :8], d[:8]
    Qp = float(dp @ np.linalg.solve(Vp, dp))
    Vs, ds = V[:12, :12], d[:12]
    Qs = float(ds @ np.linalg.solve(Vs, ds))
    cz = {k: (ctl[k] - m["controls"][k]["mean"]) / m["controls"][k]["sd"] for k in fc["control_labels"]}
    out["models"][name] = {"q": m.get("q"), "Q": Q, "limit": LIMIT, "survives_primary": Q <= LIMIT,
                           "Q_pointer_cells": Qp, "Q_spin_given_cells": Qs - Qp, "Q_heat_given_cells_and_spin": Q - Qs,
                           "marginal_z": dict(zip(fc["labels"], (d / s).tolist())),
                           "controls_z": cz, "largest_control_abs_z": max(abs(v) for v in cz.values()), "controls_pass": max(abs(v) for v in cz.values()) <= CONTROL_LIMIT}
out["primary_survivors"] = [k for k, v in out["models"].items() if v["survives_primary"]]
out["survivors_with_controls"] = [k for k, v in out["models"].items() if v["survives_primary"] and v["controls_pass"]]
# Agent B's own forecast, marginal comparison only
sd = bf["sampling_sd_signed_spin_per_issue"]
out["agent_b_forecast"] = {q: {c: {"forecast": v["signed_spin_per_issue"][c], "observed": (p["spin_plus"][c] - p["spin_minus"][c]) / N,
                                   "z_sampling_only": ((p["spin_plus"][c] - p["spin_minus"][c]) / N - v["signed_spin_per_issue"][c]) / sd[c]} for c in sd}
                           for q, v in bf["by_twin_fraction"].items()}
out["agent_b_forecast_other"] = {"joint_heat": [bf["reset"]["joint_code_heat_kBT_per_issue"], float(y[12])],
                                 "joint_bits_per_issue": [bf["reset"]["joint_code_bits_per_issue"], bits_joint / N],
                                 "separate_heat": [bf["reset"]["separate_code_heat_kBT_per_issue"], ctl["separate_heat"]],
                                 "ruler_mean_m": [bf["ruler"]["mean_m"], rc["mean_m"]], "coil_off_x": [bf["coil_off_x_control"], ctl["coil_off_x"]],
                                 "heat_given_bits_z": (float(y[12]) - bf["reset"]["calorimeter_scale"] * np.log(2) * bits_joint / N) / 0.0025}
json.dump(out, open(sys.argv[6], "w"), indent=1)
open(sys.argv[6], "a").write("\n")
print(json.dumps(out["integrity"]))
for k, v in out["models"].items():
    print("%-12s Q %9.2f  cells %8.2f  spin|cells %7.2f  heat|rest %6.2f  survives %-5s controls max|z| %5.2f pass %s" % (
        k, v["Q"], v["Q_pointer_cells"], v["Q_spin_given_cells"], v["Q_heat_given_cells_and_spin"], v["survives_primary"], v["largest_control_abs_z"], v["controls_pass"]))
print("survivors", out["primary_survivors"], "with controls", out["survivors_with_controls"])
