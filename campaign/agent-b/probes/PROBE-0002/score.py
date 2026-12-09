"""Agent B · PROBE-0002 · public scoring of frozen forecasts against the unsealed stage.

Usage: python3 score.py DESIGN.json FORECASTS.json SEALED.json SCORE.json

A bench is one calibration campaign: its specimens share one draw of the index-calibration error.
Per family the joint statistic is the sum over benches of r' S^-1 r with each rule's own predictive
covariance (48 stage readings).  A pair is "called" when |forecast difference| >= 3 predictive sd.
"""
import json
import sys
import numpy as np

RULES = ("candidate_conditioned", "rank3_timing_only", "diag_index")


def main(design_path, forecast_path, sealed_path, out_path):
    design, forecasts, sealed = (json.load(open(p)) for p in (design_path, forecast_path, sealed_path))
    thr, stage = design["thresholds"], design["stage"]
    score = {"lane": "PROBE-0002", "agent": "B", "kind": "simulation score", "families": {}, "thresholds": thr}
    for fam, benches in forecasts["families"].items():
        agg = {r: {"joint_chi2": 0.0, "n": 0, "sq": 0.0, "max_abs_residual": 0.0, "max_se": 0.0, "min_se": 9.0, "benches_resolved": 0,
                   "pairs_called": 0, "pairs_called_wrong": 0, "pairs": 0, "pair_z_abs": []} for r in RULES}
        g_stat = {"benches_identified": 0, "misses_above_tolerance": 0, "n": 0, "max_abs_residual": 0.0, "abs_residuals": []}
        bracket_ok, widths, gaps, stage_out = True, [], [], {}
        for bench, entry in benches.items():
            hid = sealed["families"][fam]["benches"][bench]
            labels = entry["labels"]
            reading = np.array([(hid["stage_counts"][lab] - stage["zero_count"]) * stage["pitch"] for lab in labels])
            stage_out.update(dict(zip(labels, reading.tolist())))
            pairs = {}
            for i, lab in enumerate(labels):
                pairs.setdefault(hid["pair"][lab], []).append(i)
            for name in RULES:
                rule, a = entry["rules"][name], agg[name]
                mean, cov = np.array(rule["span"]), np.array(rule["covariance"])
                resid = reading - mean
                a["joint_chi2"] += float(resid @ np.linalg.solve(cov, resid))
                a["n"] += len(labels)
                a["sq"] += float((resid ** 2).sum())
                a["max_abs_residual"] = max(a["max_abs_residual"], float(abs(resid).max()))
                a["max_se"], a["min_se"] = max(a["max_se"], max(rule["se"])), min(a["min_se"], min(rule["se"]))
                a["benches_resolved"] += int(rule["absolute_span_resolved"])
                for i, j in pairs.values():
                    diff = mean[i] - mean[j]
                    z = diff / np.sqrt(cov[i, i] + cov[j, j] - 2 * cov[i, j])
                    called = abs(z) >= thr["pair_call_z"]
                    a["pairs"] += 1
                    a["pairs_called"] += int(called)
                    a["pairs_called_wrong"] += int(called and np.sign(diff) != np.sign(reading[i] - reading[j]))
                    a["pair_z_abs"].append(round(float(abs(z)), 2))
            g = entry["rules"]["g597_two_colour"]
            if g["identified"]:
                miss = np.abs(reading - np.array(g["span"]))
                g_stat["benches_identified"] += 1
                g_stat["misses_above_tolerance"] += int((miss > g["tolerance"]).sum())
                g_stat["n"] += len(labels)
                g_stat["max_abs_residual"] = max(g_stat["max_abs_residual"], float(miss.max()))
                g_stat["abs_residuals"] += miss.tolist()
            lo, hi = np.array(entry["positivity_bracket"]["low"]), np.array(entry["positivity_bracket"]["high"])
            bracket_ok = bracket_ok and bool(((reading >= lo) & (reading <= hi)).all())
            widths += (hi - lo).tolist()
            gaps += [abs(reading[i] - reading[j]) / 2 for i, j in pairs.values()]
        for name in RULES:
            a = agg[name]
            a["rms_residual"] = float(np.sqrt(a.pop("sq") / a["n"]))
            a["inside_joint_99"] = bool(a["joint_chi2"] <= thr["joint_region_chi2"])
        g_stat["median_abs_residual"] = float(np.median(g_stat.pop("abs_residuals"))) if g_stat["n"] else None
        score["families"][fam] = {"rules": agg, "g597_two_colour": g_stat, "stage_reading": stage_out,
                                  "positivity_bracket_contains_stage": bracket_ok, "positivity_bracket_mean_width": float(np.mean(widths)),
                                  "matched_pair_half_gap": {"min": float(min(gaps)), "max": float(max(gaps))}}

    w, i, z = (score["families"][f]["rules"] for f in ("W", "I", "Z"))
    benches, n_pairs = design["benches_per_family"], design["benches_per_family"] * design["pairs_per_bench"]
    cw, ci, cz = w["candidate_conditioned"], i["candidate_conditioned"], z["candidate_conditioned"]
    checks = {
        "P1_W_candidate_resolves_every_bench_and_covers": bool(cw["benches_resolved"] == benches and cw["inside_joint_99"]),
        "P2_W_all_pairs_ordered": bool(cw["pairs_called"] == n_pairs and cw["pairs_called_wrong"] == 0),
        "P3_I_candidate_resolves_no_bench_and_covers": bool(ci["benches_resolved"] == 0 and ci["inside_joint_99"]),
        "P4_I_pair_differences_still_ordered": bool(ci["pairs_called"] >= thr["I_min_pairs_called"] and ci["pairs_called_wrong"] == 0),
        "P5_Z_candidate_makes_no_claim": bool(cz["benches_resolved"] == 0 and cz["pairs_called"] == 0),
        "P6_brackets_contain_every_stage_reading": bool(all(score["families"][f]["positivity_bracket_contains_stage"] for f in "WIZ")),
        "P7_no_wrong_pair_call_anywhere": bool(cw["pairs_called_wrong"] + ci["pairs_called_wrong"] + cz["pairs_called_wrong"] == 0),
    }
    rival = {
        "rank3_timing_only_outside_region": {f: bool(not score["families"][f]["rules"]["rank3_timing_only"]["inside_joint_99"]) for f in "WIZ"},
        "diag_index_pairs_called_in_I": i["diag_index"]["pairs_called"],
        "diag_index_joint_chi2": {f: score["families"][f]["rules"]["diag_index"]["joint_chi2"] for f in "WIZ"},
        "g597_two_colour_benches_identified": {f: score["families"][f]["g597_two_colour"]["benches_identified"] for f in "WIZ"},
        "g597_two_colour_misses": {f: "%d of %d" % (score["families"][f]["g597_two_colour"]["misses_above_tolerance"], score["families"][f]["g597_two_colour"]["n"]) for f in "WIZ"},
    }
    score["candidate_checks"] = checks
    score["rival_outcomes"] = rival
    score["verdict"] = ("PASS: conditioning rule holds; absolute span and pair differences separate as forecast"
                        if all(checks.values()) else "FAIL: " + ", ".join(k for k, v in checks.items() if not v))
    json.dump(score, open(out_path, "w"), indent=1)
    print(score["verdict"])
    for fam in "WIZ":
        r, g = score["families"][fam]["rules"], score["families"][fam]["g597_two_colour"]
        c = r["candidate_conditioned"]
        print(" %s candidate chi2 %.1f SE %.4f-%.4f resolved %d/%d pairs %d/%d wrong %d | rank3 chi2 %.4g | diag chi2 %.1f pairs %d | g597 misses %d/%d max %.3f | half-gap %.4f-%.4f" % (
            fam, c["joint_chi2"], c["min_se"], c["max_se"], c["benches_resolved"], benches, c["pairs_called"], n_pairs, c["pairs_called_wrong"],
            r["rank3_timing_only"]["joint_chi2"], r["diag_index"]["joint_chi2"], r["diag_index"]["pairs_called"],
            g["misses_above_tolerance"], g["n"], g["max_abs_residual"],
            score["families"][fam]["matched_pair_half_gap"]["min"], score["families"][fam]["matched_pair_half_gap"]["max"]))


if __name__ == "__main__":
    main(*sys.argv[1:5])
