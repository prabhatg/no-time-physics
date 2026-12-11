#!/usr/bin/env python3
"""PROBE-0032 · checks and declared sensitivities, made after the score.  None changes the verdict of record.
Usage: python3 post-score/extras.py <study dir> <out.json>      Standard library only."""
import itertools, json, math, pathlib, statistics, sys
root = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(root)); import score as S
design = json.load(open(root / "design.json")); rd = json.load(open(root / "inputs/readings.json")); t = json.load(open(root / "inputs/transcriptions.json")); x = json.load(open(root / "post-score/sensitivity-inputs.json"))
base = S.score(design, rd); L0 = design["local_limit"]; LN2 = math.log(2); o = {"verdict_of_record": base["verdict"], "K": base["K"], "family_limit": base["family_limit"]}
lam238 = LN2 / t["uranium"]["half_life_238_y"][0]; lab = {k: {v["label"]: (v["ln_rho"], v["s"]) for v in vs} for k, vs in rd["lab"].items()}
def lim(K): return statistics.NormalDist().inv_cdf(1 - design["family_wise_alpha"] / (2 * K))
o["primary_rows"] = {k: dict(state=v["identity"], f_percent=[round(100 * a, 3) for a in v["f_range"]], z=[round(a, 2) for a in v["z_range"]]) for k, v in base["rows"].items() if v["z_range"]}
o["primary_rows_by_laboratory_value"] = {r["id"]: {l: round(100 * (r["measurements"][0]["lnR"] - lab[r["nuclide"]][l][0]), 3) for l in lab[r["nuclide"]]} for r in rd["rows"] if r["measurements"][0]["lnR"] is not None}
# 1. rubidium: the contrast set apart, and the two unattributed intrusion values
R = {r["id"]: r["measurements"][0] for r in rd["rows"]}; a, b = R["Rb/Kovdor"], R["Rb/Phalaborwa"]; d = a["lnR"] - b["lnR"]
o["S1_rubidium"] = {"Kovdor_minus_Phalaborwa_percent": 100 * d, "z_at_correlation_0": d / math.hypot(a["s"], b["s"]), "z_at_correlation_0.9": d / math.sqrt(a["s"] ** 2 + b["s"] ** 2 - 1.8 * a["s"] * b["s"]), "spans_epochs": True,
    "unattributed_2011_values_percent_from_each_laboratory_value": [{l: round(100 * (math.log(LN2 / (v * 1e9) / lam238) - lab["Rb87"][l][0]), 3) for l in lab["Rb87"]} for v, s in t["unattributed"]["Rb87_two_of_three_intrusions_2011"]],
    "largest_z_of_those": max(abs((math.log(LN2 / (v * 1e9) / lam238) - lr) / math.hypot(s / v, ls)) for v, s in t["unattributed"]["Rb87_two_of_three_intrusions_2011"] for lr, ls in lab["Rb87"].values())}
# 2. the two uranium chains (rows apart: protactinium-231 unbounded)
U = {k: (math.log(v["d75"][0] / v["d68"][0]), math.hypot(v["d75"][1] / 2 / v["d75"][0], v["d68"][1] / 2 / v["d68"][0]), v["epoch"]) for k, v in x["uranium_2006"]["samples"].items()}
sj = math.hypot(t["uranium"]["half_life_238_y"][1] / t["uranium"]["half_life_238_y"][0], t["uranium"]["half_life_235_y"][1] / t["uranium"]["half_life_235_y"][0])
pz = [(p, q, (U[p][0] - U[q][0]) / math.hypot(U[p][1], U[q][1])) for p, q in itertools.combinations(U, 2)]; KU = len(U) + len(pz)
o["S2_uranium"] = {"excess_of_L235_over_L238_against_the_counting_ratio_percent": {k: round(100 * v[0], 4) for k, v in U.items()}, "internal_standard_uncertainty_percent": {k: round(100 * v[1], 4) for k, v in U.items()},
    "counting_ratio_standard_uncertainty_percent": 100 * sj, "identity_z": {k: round(v[0] / math.hypot(v[1], sj), 2) for k, v in U.items()}, "all_ten_positive": all(v[0] > 0 for v in U.values()),
    "mean_percent": 100 * statistics.mean(v[0] for v in U.values()), "spread_percent": [100 * min(v[0] for v in U.values()), 100 * max(v[0] for v in U.values())],
    "contrasts": len(pz), "largest_contrast_z": max(pz, key=lambda p: abs(p[2])), "contrasts_beyond_local_limit": [[p, q, round(z, 2)] for p, q, z in pz if abs(z) > L0], "family_limit_if_these_were_primary": lim(KU),
    "cross_epoch_largest_z": max((abs(z) for p, q, z in pz if U[p][2] != U[q][2]), default=None), "thorium_end_not_applied": "the paper prints the thorium shift for three samples only, as discordance; not applied here",
    "why_only_a_sensitivity": "excess protactinium-231 is object-dependent and unbounded in the source"}
# 3. rhenium with the generic closure bound (rows apart: no closure assertion tied to a named system)
Re = x["rhenium_2007"]["systems"]; hi = x["rhenium_2007"]["generic_bound_My"][1]
V = {k: ([math.log(v[0]), math.log(v[0]) + hi / v[2]], v[1] / 2 / v[0], "young" if v[2] < 1000 else "middle", v[3]) for k, v in Re.items()}
rz = []
for p, q in itertools.combinations(V, 2):
    zs = [(yp - yq) / math.hypot(V[p][1], V[q][1]) for yp in V[p][0] for yq in V[q][0]]; rz.append((p, q, min(zs), max(zs)))
o["S3_rhenium"] = {"systems": len(V), "contrasts": len(rz), "all_variants_inside_local_limit": sum(1 for r in rz if max(abs(r[2]), abs(r[3])) <= L0), "model_unresolved": [[r[0], r[1], round(r[2], 2), round(r[3], 2)] for r in rz if max(abs(r[2]), abs(r[3])) > L0 and min(abs(r[2]), abs(r[3])) <= L0],
    "wholly_beyond_local_limit": [[r[0], r[1], round(r[2], 2), round(r[3], 2)] for r in rz if r[2] > L0 or r[3] < -L0], "largest_abs_z": max(max(abs(r[2]), abs(r[3])) for r in rz),
    "spread_of_constants_percent_no_bound": 100 * (max(v[0][0] for v in V.values()) - min(v[0][0] for v in V.values())), "closure_end_percent_largest": 100 * hi / min(v[2] for v in Re.values()),
    "identity": "not computed: no laboratory rhenium value was reached", "why_only_a_sensitivity": "no system-specific closure assertion; the bound is generic"}
# 4. lutetium: meteorite phosphates and the dolerite mean (composite) against each other and against the laboratory values reached
ph = t["for_sensitivities"]["Lu176_phosphates_2005_lambda"]; dm = t["for_sensitivities"]["Lu176_dolerite_mean_2004_lambda"]
rel = lambda p, q: (100 * math.log(p[0] / q[0]), math.log(p[0] / q[0]) / math.hypot(p[1] / p[0], q[1] / q[0]))
o["S4_lutetium"] = {"phosphates_against_dolerite_mean_percent_and_z": {k: [round(v, 2) for v in rel(ph[k], dm)] for k in ph},
    "rock_values_against_each_laboratory_value_percent": {name: {l: round(100 * (math.log(val[0] / lam238) - lr), 2) for l, (lr, ls) in lab["Lu176"].items()} for name, val in list(ph.items()) + [("dolerite mean", dm)]},
    "laboratory_values_spread_percent": 100 * (max(v[0] for v in lab["Lu176"].values()) - min(v[0] for v in lab["Lu176"].values())), "why_only_a_sensitivity": "no closure assertion reached for the phosphates; the dolerite mean is a composite"}
# 5. coverage and laboratory cuts
alt = json.loads(json.dumps(rd))
for vs in alt["lab"].values():
    for v in vs: v["s"] /= 2
for r in alt["rows"]:
    for m in r["measurements"]:
        if m["s"] is not None and r["id"] == "Rb/Kovdor": m["s"] /= 2
h = S.score(design, alt); o["S5_unstated_coverages_halved"] = {"verdict": h["verdict"], "rows": {k: [v["identity"], [round(a, 2) for a in v["z_range"]]] for k, v in h["rows"].items() if v["z_range"]}}
cut = json.loads(json.dumps(rd)); cut["lab"]["Rb87"] = [v for v in cut["lab"]["Rb87"] if "1977" not in v["label"]]; c = S.score(design, cut)
o["S6_laboratory_cut_1985_and_2000"] = {"verdict": c["verdict"], "note": "the cut removes only the 1977 accumulation experiment from the values reached; rubidium rows", "rows": {k: [v["identity"], [round(a, 2) for a in v["z_range"]]] for k, v in c["rows"].items() if v["z_range"] and k.startswith("Rb")}}
# forecast
p = {"FAIL-TRANSFER": 0.30, "UNRESOLVED-MODEL": 0.25, "UNRESOLVED-SUGGESTIVE": 0.20, "PASS": 0.10, "UNRESOLVED-INCOMPLETE": 0.10, "FAIL-IDENTITY": 0.05}
o["forecast_agent_b"] = {"probabilities": p, "outcome": "UNRESOLVED-INCOMPLETE", "brier": sum((v - (k == "UNRESOLVED-INCOMPLETE")) ** 2 for k, v in p.items()),
    "items": {"rubidium identity rows inside for counting and ingrowth": True, "a lutetium meteoritic-terrestrial contrast suggestive or outside": "not testable: none admitted; in the sensitivity the phosphates agree with the dolerite mean", "every rhenium contrast inside": "not testable in the primary graph; true in the sensitivity",
              "lutetium identity model-unresolved": "not testable: no lutetium row has a value; the laboratory values reached differ by nine percent", "potassium row suggestive or outside, low by about one percent": False, "uranium-235 rows within 0.2 percent": "true in the sensitivity", "samarium has no cross-epoch contrast": True}, "agent_a": "sealed, unopened"}
json.dump(o, open(sys.argv[2], "w"), indent=1, sort_keys=True, ensure_ascii=False, default=list)
