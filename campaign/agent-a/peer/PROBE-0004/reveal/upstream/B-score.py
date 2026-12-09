"""Agent B · PROBE-0004 · evaluator.  Run once after the reveal.

Usage: python3 score.py DESIGN.json INPUTS.json FORECASTS.json SEALED.json OUT.json [PEER_FORECAST.json ...]

Stage length of a launch: sign (count - home count) / |unit count - home count|, with sign, zero and pitch
taken from the two public fiducial reads.  Every read (two fiducials and each launch) carries the same
independent variance v counts^2 (read noise plus rounding), so with p = 1/|unit - home| the stage
covariance is p^2 v [delta_ij + (1 - x_i)(1 - x_j) + x_i x_j]: the zero and the pitch errors are shared.
Residuals are stage length minus forecast; covariance is stage plus forecast.

A peer forecast file has families -> bench -> {"labels", "span", "covariance"} in T571 length units, and
optionally "additivity_call": "shorter" | "longer" | "none" per bench.
"""
import json
import sys
import numpy as np


def stage_lengths(inputs, counts):
    t = inputs["stage_transfer"]
    span = t["unit_fiducial_count"] - t["home_fiducial_count"]
    return np.sign(span) * (np.asarray(counts, dtype=float) - t["home_fiducial_count"]) / abs(span), 1.0 / abs(span)


def stage_cov(x, pitch, design):
    v = design["stage"]["per_read_variance_counts2"]
    return pitch ** 2 * v * (np.eye(len(x)) + np.outer(1 - x, 1 - x) + np.outer(x, x))


def quad(d, cov):
    return float(d @ np.linalg.solve(cov, d))


def block_diag(blocks):
    n = sum(len(b) for b in blocks)
    out, i = np.zeros((n, n)), 0
    for b in blocks:
        out[i:i + len(b), i:i + len(b)] = b
        i += len(b)
    return out


def main(design_path, inputs_path, forecasts_path, sealed_path, out_path, *peers):
    design, inputs, fc, sealed = (json.load(open(p)) for p in (design_path, inputs_path, forecasts_path, sealed_path))
    th = design["thresholds"]
    out = {"lane": "PROBE-0004", "agent": "B", "kind": "simulation score", "families": {}, "peers": {}}
    t = inputs["stage_transfer"]
    out["stage_transfer"] = {"sign": int(np.sign(t["unit_fiducial_count"] - t["home_fiducial_count"])), "pitch": 1.0 / abs(t["unit_fiducial_count"] - t["home_fiducial_count"]),
                             "pitch_relative_sd": float(np.sqrt(2 * design["stage"]["per_read_variance_counts2"]) / abs(t["unit_fiducial_count"] - t["home_fiducial_count"])),
                             "true_pitch": sealed["stage"]["pitch"], "true_sign": sealed["stage"]["sign"]}
    out["commissioning"] = {}
    for name, c in inputs["commissioning"].items():
        x, _ = stage_lengths(inputs, [c["stage_count"]])
        out["commissioning"][name] = {"stage_length": float(x[0]), "camera_length": c["camera_mark"] / c["camera_marks_per_unit"]}
    rec_sets = {"single_or_none": ([], [], []), "double_additive": ([], [], []), "double_compressed": ([], [], [])}
    calls = []
    for fam in design["families"]:
        labels_all, x_all, bench_of = [], [], []
        per_rule = {r: ([], []) for r in ("candidate_conditioned", "rank3_timing_only", "diag_index")}
        res = {"benches": {}}
        inside_bracket = 0
        for bench, entry in fc["families"][fam].items():
            s = sealed["families"][fam]["benches"][bench]
            labels = entry["labels"]
            x, pitch = stage_lengths(inputs, [s["stage_counts"][lab] for lab in labels])
            labels_all += labels
            x_all += x.tolist()
            for r in per_rule:
                per_rule[r][0].append(np.array(entry["rules"][r]["span"]))
                per_rule[r][1].append(np.array(entry["rules"][r]["covariance"]))
            b = entry["positivity_bracket"]
            inside_bracket += int(np.sum((x >= np.array(b["low"])) & (x <= np.array(b["high"]))))
            g = s["double_pulse_gain"]
            c = entry["rules"]["candidate_conditioned"]
            truth_call = "shorter" if g < 1 else "none"
            calls.append({"family": fam, "bench": bench, "gain": g, "call": c["additivity_call"]["call"], "z": c["additivity_call"]["z"],
                          "shift": c["additivity_call"]["shift"], "se": c["additivity_call"]["se"], "correct": c["additivity_call"]["call"] == truth_call,
                          "false_call": c["additivity_call"]["call"] == "longer" or (g == 1 and c["additivity_call"]["call"] != "none"),
                          "resolved": c["absolute_span_resolved"], "max_se": max(c["se"])})
            ra = entry["rules"]["records_additive"]
            recs = [tuple(inputs["families"][fam][bench]["records"][lab]) for lab in labels]
            for i, rec in enumerate(recs):
                key = "single_or_none" if rec != (1, 1) else ("double_additive" if g == 1 else "double_compressed")
                rec_sets[key][0].append(x[i]); rec_sets[key][1].append(ra["span"][i]); rec_sets[key][2].append(ra["se"][i])
            stage_double = [x[i] for i, rec in enumerate(recs) if rec == (1, 1)]
            res["benches"][bench] = {"stage_length": x.tolist(), "double_pulse_stage_mean": float(np.mean(stage_double)), "double_pulse_gain": g}
        x_all = np.array(x_all)
        s_stage = stage_cov(x_all, pitch, design)
        for r, (means, covs) in per_rule.items():
            d = x_all - np.concatenate(means)
            cov = block_diag(covs) + s_stage
            chi2 = quad(d, cov)
            res[r] = {"chi2": chi2, "limit": th["family_chi2"], "inside": chi2 <= th["family_chi2"], "max_abs_residual": float(np.abs(d).max()),
                      "rms_residual": float(np.sqrt((d ** 2).mean())), "max_forecast_se": float(np.sqrt(np.diag(block_diag(covs)).max()))}
        res["positivity_bracket_contains"] = [inside_bracket, len(x_all)]
        out["families"][fam] = res
        for peer in peers:
            pf = json.load(open(peer))
            if fam in pf.get("families", {}):
                means = [np.array(pf["families"][fam][b]["span"]) for b in fc["families"][fam]]
                covs = [np.array(pf["families"][fam][b]["covariance"]) for b in fc["families"][fam]]
                assert all(pf["families"][fam][b]["labels"] == fc["families"][fam][b]["labels"] for b in fc["families"][fam])
                d = x_all - np.concatenate(means)
                chi2 = quad(d, block_diag(covs) + s_stage)
                out["peers"].setdefault(peer.split("/")[-1], {})[fam] = {
                    "chi2": chi2, "limit": th["family_chi2"], "inside": chi2 <= th["family_chi2"], "max_abs_residual": float(np.abs(d).max()),
                    "rms_residual": float(np.sqrt((d ** 2).mean())), "max_forecast_se": float(np.sqrt(np.diag(block_diag(covs)).max())),
                    "calls": {b: pf["families"][fam][b].get("additivity_call") for b in fc["families"][fam]}}
    out["additivity_calls"] = calls
    out["records_additive"] = {}
    sh = design["shuttle"]
    for key, (x, f, se) in rec_sets.items():
        x, f = np.array(x), np.array(f)
        k = np.sqrt((f + 1) ** 2 - 1)
        jac = np.stack([k * k / np.sqrt(1 + k * k), -f], axis=1)
        cov = jac @ jac.T * sh["supplied_fractional_offset_halfwidth"] ** 2 / 3.0 + stage_cov(x, pitch, design)
        limit = th["records_single_chi2"] if key == "single_or_none" else th["records_double_chi2"]
        chi2 = quad(x - f, cov)
        out["records_additive"][key] = {"n": len(x), "chi2": chi2, "limit": limit, "inside": chi2 <= limit, "max_abs_residual": float(np.abs(x - f).max())}
    fam = out["families"]
    w_calls = [c for c in calls if c["family"] == "W"]
    checks = {
        "S1_W_candidate_inside_and_resolved": fam["W"]["candidate_conditioned"]["inside"] and all(c["resolved"] for c in w_calls),
        "S2_W_every_bench_called_correctly": all(c["correct"] for c in w_calls),
        "S3_no_false_call_in_any_bench": not any(c["false_call"] for c in calls),
        "S4_Z_candidate_inside_unresolved_and_bracketed": fam["Z"]["candidate_conditioned"]["inside"] and not any(c["resolved"] for c in calls if c["family"] == "Z")
                                                          and fam["Z"]["positivity_bracket_contains"][0] == fam["Z"]["positivity_bracket_contains"][1],
        "S5_rank3_outside_on_I_and_Z": (not fam["I"]["rank3_timing_only"]["inside"]) and (not fam["Z"]["rank3_timing_only"]["inside"]),
        "S6_records_rule_passes_controls_and_fails_compressed": out["records_additive"]["single_or_none"]["inside"] and out["records_additive"]["double_additive"]["inside"]
                                                                and not out["records_additive"]["double_compressed"]["inside"],
        "S7_I_candidate_inside": fam["I"]["candidate_conditioned"]["inside"],
    }
    out["checks"] = checks
    forecast_ok = checks["S1_W_candidate_inside_and_resolved"] and checks["S4_Z_candidate_inside_unresolved_and_bracketed"] and checks["S7_I_candidate_inside"] and checks["S3_no_false_call_in_any_bench"]
    out["verdict"] = ("PASS: the optical instrument recovers the stage mark where it is conditioned to, says so where it is not, and finds the launches the records rule gets wrong"
                      if all(checks.values()) else "FAIL-FORECAST" if not forecast_ok else "FAIL-DISCRIMINATION")
    json.dump(out, open(out_path, "w"), indent=1)
    print(out["verdict"])
    for f_ in design["families"]:
        print("  %s  " % f_ + "  ".join("%s %.1f%s" % (r.split("_")[0], fam[f_][r]["chi2"], "" if fam[f_][r]["inside"] else "*") for r in ("candidate_conditioned", "rank3_timing_only", "diag_index")),
              " bracket %d/%d" % tuple(fam[f_]["positivity_bracket_contains"]), " calls:", " ".join("%s(%s,z=%.1f)" % (c["call"], "g=%.3f" % c["gain"], c["z"]) for c in calls if c["family"] == f_))
    print("  records rule:", {k: (v["n"], round(v["chi2"], 1), v["inside"]) for k, v in out["records_additive"].items()})
    print("  checks:", {k.split("_")[0]: v for k, v in checks.items()})
    for name, p in out["peers"].items():
        print("  peer %s:" % name, {f_: (round(v["chi2"], 1), v["inside"]) for f_, v in p.items()})


if __name__ == "__main__":
    main(*sys.argv[1:])
