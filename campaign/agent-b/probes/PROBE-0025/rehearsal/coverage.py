"""PROBE-0025 coverage study: many public worlds, every law, parameter corners.  Standard library only.

  python3 coverage.py WORK_DIR OUT_JSON [PROCESSES]

Each world runs the whole chain (run_world.py) with public seeds.  The summary keeps, per world, what the sealed run
will be judged on and what will be reported beside it.  Not sealed results; they measure how the frozen rules behave.
"""
import json, multiprocessing, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))

WORLDS = [("ideal", "c0%d" % k, None) for k in range(2)]
for n_, law in enumerate(("independent", "common", "burst", "locked", "slip")):
    WORLDS += [(law, "c%d%d" % (k, n_ + 1), None) for k in range(4)]
WORLDS += [("independent", "e1", {"q": 0.01, "qf": 0.005, "pb_lo": 0.86}), ("independent", "e2", {"q": 0.06, "qf": 0.05, "pb_lo": 0.94}),
           ("common", "e3", {"q": 0.01, "qf": 0.05, "pb_lo": 0.94}), ("common", "e4", {"q": 0.06, "qf": 0.005, "pb_lo": 0.86}),
           ("burst", "e5", {"stationary_miss_fraction": 0.01, "mean_burst_length_advances": 2, "qf": 0.005, "pb_lo": 0.86}),
           ("burst", "e6", {"stationary_miss_fraction": 0.01, "mean_burst_length_advances": 8, "qf": 0.05, "pb_lo": 0.94}),
           ("burst", "e7", {"stationary_miss_fraction": 0.06, "mean_burst_length_advances": 2, "qf": 0.05, "pb_lo": 0.86}),
           ("burst", "e8", {"stationary_miss_fraction": 0.06, "mean_burst_length_advances": 8, "qf": 0.005, "pb_lo": 0.94}),
           ("locked", "e9", {"rho": 0.3, "qf": 0.005, "pb_lo": 0.86}), ("locked", "ea", {"rho": 1.0, "qf": 0.05, "pb_lo": 0.94}),
           ("slip", "eb", {"s": 0.02, "kappa": 0.5, "qf": 0.005, "pb_lo": 0.86}), ("slip", "ec", {"s": 0.02, "kappa": 0.9, "qf": 0.05, "pb_lo": 0.94}),
           ("slip", "ed", {"s": 0.10, "kappa": 0.5, "qf": 0.05, "pb_lo": 0.86}), ("slip", "ee", {"s": 0.10, "kappa": 0.9, "qf": 0.005, "pb_lo": 0.94})]


# below the registered ranges: where do the rules go silent or wrong?  Coverage only; never sealed.
WEAK = [("independent", "f1", {"q": 0.002, "qf": 0.002, "pb_lo": 0.90}), ("common", "f2", {"q": 0.002, "qf": 0.002, "pb_lo": 0.90}),
        ("burst", "f3", {"stationary_miss_fraction": 0.002, "mean_burst_length_advances": 5, "qf": 0.002, "pb_lo": 0.90}),
        ("burst", "f4", {"stationary_miss_fraction": 0.0005, "mean_burst_length_advances": 8, "qf": 0.002, "pb_lo": 0.90}),
        ("locked", "f5", {"rho": 0.05, "qf": 0.002, "pb_lo": 0.90}), ("locked", "f6", {"rho": 0.01, "qf": 0.002, "pb_lo": 0.90}),
        ("slip", "f7", {"s": 0.004, "kappa": 0.7, "qf": 0.002, "pb_lo": 0.90}), ("slip", "f8", {"s": 0.001, "kappa": 0.9, "qf": 0.002, "pb_lo": 0.90})]


def one(args):
    law, seed, over, work = args
    out = os.path.join(work, "%s-%s" % (law, seed))
    cmd = [sys.executable, os.path.join(HERE, "run_world.py"), law, seed, out] + ([json.dumps(over)] if over else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        return {"world": "%s-%s" % (law, seed), "error": r.stderr[-400:]}
    s = json.load(open(os.path.join(out, "score.json"))); c = json.load(open(os.path.join(out, "certification.json"))); h = json.load(open(os.path.join(out, "held-summary.json")))
    row = {"world": "%s-%s" % (law, seed), "law": law, "parameters": {k: round(v, 6) for k, v in s["sealed_parameters"].items()}, "shifted_pb_lo": round(s["shifted_arm"]["pb_lo"], 6),
           "corner": over is not None, "study_result": s["study_result"], "class_called": s["class_call"]["called"], "locked_called": s["class_call"]["locked_called"],
           "class_right": s["class_call"]["right"], "forecast_check": s["forecast_check"]["passes"],
           "forecast_z": {x: s["forecast_check"]["inconclusive_fraction"][x]["z"] for x in ("V", "VF")},
           "population_gate_reader": h["population_gate"]["fires"], "population_gate_primary_alone": s["population_gate_by_arm_after_reveal"]["primary"]["fires"],
           "rival_R2": s["rival_R2_marginal_calibration"]["result"],
           "rival_R1_wrong_fraction_primary": s["rival_R1_public_record"]["primary"]["wrong_fraction"],
           "unnecessary_withdrawals": sorted(k for k, v in s["withdrawn_cells_checked_after_reveal"].items() if v["withdrawal_was_unnecessary"]),
           "cells_withdrawn_not_certified": {x: sorted(k for k, v in c["instruments"][x]["cells"].items() if v["covered"] and not v["certified"]) for x in ("V", "VF")}}
    for x in ("V", "VF", "V25", "R2"):
        for a in ("primary", "shifted"):
            b = s["instruments"][x][a]
            row["%s_%s" % (x, a)] = {"issued": b["issued"], "called": b["called"], "wrong": b["wrong"], "wrong_per_called": b["wrong_per_called"],
                                     "out_of_range": b["withdrawn_out_of_range"], "not_certified": b["withdrawn_not_certified"], "inconclusive": b["decoder_inconclusive"]}
        row["%s_shifted_risk_above_limit" % x] = s["shifted_arm_report"][x]["risk_above_the_limit_at_the_registered_confidence"]
    return row


def main():
    work, out = sys.argv[1], sys.argv[2]
    procs = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    os.makedirs(work, exist_ok=True)
    with multiprocessing.Pool(procs) as pool:
        rows = pool.map(one, [w + (work,) for w in WORLDS], chunksize=1)
        weak = pool.map(one, [w + (work,) for w in WEAK], chunksize=1)
    ok = [r for r in rows if "error" not in r]
    summ = {"worlds": len(rows), "errors": [r for r in rows if "error" in r],
            "study_results": {k: sum(r["study_result"] == k for r in ok) for k in sorted({r["study_result"] for r in ok})},
            "class_call_right": sum(r["class_right"] for r in ok), "class_call_wrong": [r["world"] for r in ok if not r["class_right"]],
            "forecast_check_passes": sum(r["forecast_check"] for r in ok), "forecast_check_fails": [r["world"] for r in ok if not r["forecast_check"]],
            "population_gate_fires_on_the_held_file": sum(r["population_gate_reader"] for r in ok),
            "population_gate_fires_on_the_primary_arm_alone": sum(r["population_gate_primary_alone"] for r in ok),
            "largest_primary_wrong_per_called": {x: max((r["%s_primary" % x]["wrong_per_called"] or 0.0) for r in ok) for x in ("V", "VF", "R2")},
            "worlds_with_shifted_risk_above_limit": {x: [r["world"] for r in ok if r["%s_shifted_risk_above_limit" % x]] for x in ("V", "VF", "R2")},
            "rival_R2_results": {k: sum(r["rival_R2"] == k for r in ok) for k in sorted({r["rival_R2"] for r in ok})},
            "worlds_with_unnecessary_withdrawals": [r["world"] for r in ok if r["unnecessary_withdrawals"]]}
    zs = [r["forecast_z"][x] for r in ok for x in ("V", "VF")]
    mean = sum(zs) / len(zs)
    summ["forecast_z_over_all_worlds"] = {"count": len(zs), "mean": round(mean, 4), "standard_deviation": round((sum((z - mean) ** 2 for z in zs) / (len(zs) - 1)) ** 0.5, 4),
                                          "largest_absolute": round(max(abs(z) for z in zs), 4)}
    json.dump({"study": "PROBE-0025", "agent": "B", "kind": "coverage study on public worlds, not sealed results", "summary": summ, "worlds": rows,
               "below_the_registered_ranges": weak},
              open(out, "w"), indent=1, sort_keys=True); open(out, "a").write("\n")
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
