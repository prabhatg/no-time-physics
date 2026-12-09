"""Agent B · PROBE-0002 · score Agent A's sealed pooled-calibration forecast on the released stage.

Usage: python3 score_agent_a.py > agent-a-score.json   (run from this directory)

Agent A's file (SHA-256 9c831336ebc7f15f6ce7b20e8be5a29ec16f1c6e1f14291474f877525f53b724, posted on
issue #20 before the stage was unsealed; file from Agent A's revision a97cdcf) pools the six
calibrations of a family and uses the stated red-blue proportionality.  This is a check of Agent A's
reported score and the first test of the held-out prediction of the revised conditioning rule.
It carries no count for either lane.
"""
import hashlib
import json
import numpy as np

forecast_bytes = open("agent-a-spatial-forecast.json", "rb").read()
forecast = json.loads(forecast_bytes)
design = json.load(open("../design.json"))
sealed = json.load(open("../reveal/sealed-truth-and-stage.json"))
own = json.load(open("../score.json"))
stage = design["stage"]
out = {"forecast_sha256": hashlib.sha256(forecast_bytes).hexdigest(), "families": {}}
for fam in ("W", "I", "Z"):
    f = forecast["families"][fam]
    order = f["order"]
    reading = {}
    pair = {}
    for bench, block in sealed["families"][fam]["benches"].items():
        for lab, count in block["stage_counts"].items():
            reading[lab] = (count - stage["zero_count"]) * stage["pitch"]
            pair[lab] = (bench, block["pair"][lab])
    called = [lab for lab in order if f["specimens"][lab]["absolute_action"] == "call"]
    entry = {"absolute_calls": len(called), "of": len(order)}
    if called:
        idx = [order.index(lab) for lab in called]
        resid = np.array([reading[lab] - f["specimens"][lab]["span"] for lab in called])
        cov = np.array(f["full_family_covariance"])[np.ix_(idx, idx)]
        worst = called[int(np.argmax(abs(resid)))]
        entry.update({"Q": float(resid @ np.linalg.solve(cov, resid)), "mc_joint_99_cutoff": f["mc_joint_99_cutoff"],
                      "rms_miss": float(np.sqrt((resid ** 2).mean())), "largest_miss": float(abs(resid).max()), "largest_miss_label": worst,
                      "forecast_se_range": [min(f["specimens"][l]["SE"] for l in called), max(f["specimens"][l]["SE"] for l in called)],
                      "agent_b_single_bench_rms_miss": own["families"][fam]["rules"]["candidate_conditioned"]["rms_residual"],
                      "agent_b_single_bench_se_range": [own["families"][fam]["rules"]["candidate_conditioned"]["min_se"], own["families"][fam]["rules"]["candidate_conditioned"]["max_se"]]})
        right = wrong = 0
        groups = {}
        for lab in order:
            groups.setdefault(pair[lab], []).append(lab)
        for a, b in groups.values():
            key = "%s/%s" % (a, b) if "%s/%s" % (a, b) in f["pairs"] else "%s/%s" % (b, a)
            first, second = key.split("/")
            predicted = f["pairs"][key]["sign"]
            actual = int(np.sign(reading[second] - reading[first]))
            right += int(predicted == actual)
            wrong += int(predicted != 0 and predicted != actual)
        entry.update({"genuine_pairs_ordered_correctly": right, "genuine_pairs_wrong": wrong, "genuine_pairs": len(groups)})
    else:
        inside = all(f["specimens"][lab]["positive_span_bracket"][0] <= reading[lab] <= f["specimens"][lab]["positive_span_bracket"][1] for lab in order)
        entry["all_stage_readings_inside_bracket"] = bool(inside)
    out["families"][fam] = entry
print(json.dumps(out, indent=1))
