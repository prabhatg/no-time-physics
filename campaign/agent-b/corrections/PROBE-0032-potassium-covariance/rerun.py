#!/usr/bin/env python3
"""T623 (PROBE-0032) · correction: the potassium row set apart.  Usage: python3 rerun.py <study dir> <out dir>
Runs the frozen scorer of the study on its reading file with the potassium row's measurement withdrawn, and computes
the withdrawn row's z at both ends of the unknown correlation between the two laboratory quantities it uses.
Nothing in the study directory or its archive is changed.  Standard library only."""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); sys.path.insert(0, str(root)); import score as S
design = json.load(open(root / "design.json")); rd = json.load(open(root / "inputs/readings.json")); t = json.load(open(root / "inputs/transcriptions.json"))
row = next(r for r in rd["rows"] if r["id"] == "K/Phalaborwa"); kept = dict(row["measurements"][0])
row["measurements"] = [dict(label="withdrawn: the rock-side logarithm uses the laboratory beta-minus probability and the laboratory side uses the total half-life from the same standardization; their covariance is not published", lnR=None, s=None)]
rd["what"] += "; corrected after the score: the potassium row's measurement withdrawn"
json.dump(rd, open(out / "readings-corrected.json", "w"), indent=1, ensure_ascii=False)
sc = S.score(design, rd); json.dump(sc, open(out / "score-corrected.json", "w"), indent=1, sort_keys=True)
# the withdrawn row as a sensitivity, at both ends of the unknown correlation
m = t["rows"]["K/Phalaborwa"]["measurements"][0]; lab = t["laboratory"]["K40"][0]; pb, spb = lab["beta_minus_probability"]; T, sT = lab["half_life_Gy"]
sl, ss = m["slope"]; ss /= 2; u, su = m["uranium_lead_age_My"]; x = sl / pb; L = math.log(1 + x); g = x / ((1 + x) * L)            # |d ln L / d ln(slope)| = |d ln L / d ln(p_beta)|
f = kept["lnR"] - rd["lab"]["K40"][0]["ln_rho"]; other2 = (g * ss / sl) ** 2 + (su / u) ** 2 + rd["s_ln_U"] ** 2; a, b = g * spb / pb, sT / T
# f = ... - g * dln(p_beta) + dln(T_total): variance other2 + a^2 + b^2 - 2 rho a b
ends = {rho: f / math.sqrt(other2 + a * a + b * b - 2 * rho * a * b) for rho in (-1.0, 0.0, 1.0)}
json.dump(dict(verdict_corrected=sc["verdict"], rows_with_a_value=sorted(k for k, v in sc["rows"].items() if v["z_range"]), K=sc["K"], family_limit=sc["family_limit"],
               potassium_row_as_sensitivity=dict(f_percent=100 * f, z_as_first_scored=f / math.sqrt(other2 + a * a + b * b), z_at_correlation_minus_1=ends[-1.0], z_at_correlation_plus_1=ends[1.0],
                                                 terms=dict(beta_probability_through_the_rock_logarithm=a, total_half_life=b, everything_else=math.sqrt(other2)),
                                                 what_it_is="the total potassium-40 logarithm against uranium, inferred through the beta branch; not a direct comparison of a beta-decay clock")),
          open(out / "summary.json", "w"), indent=1, sort_keys=True)
print(sc["verdict"]); print(json.load(open(out / "summary.json"))["potassium_row_as_sensitivity"])
