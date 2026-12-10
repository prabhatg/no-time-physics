"""Agent B · LAW-0032 apparatus · frozen forecasts of Agent B's rules.  Reads the public commissioning records only.

Usage: python3 forecast.py COMMISSIONING.json FORECASTS.json           (standard library only)

Observable per held arm: the routed share q = r_A / (r_A + r_B), with r_A = 3 ticks_A + residue_A + refused_A and
r_B = 5 ticks_B + residue_B + refused_B summed over the arm's preparations.  Refused deliveries are logged at their
counter, so the share measures the scatterer and not the readers.  Three rules:
  unit_balance     q = 1/2 exactly on every path.  This is how Agent B reads the routing part of LAW-0032 v1; Agent A
                   registers its own intervals and scorer, and those are the candidate's forecast of record
  fitted_balance   q on every path equals the share measured on the balanced calibration arm: both counters keep one
                   path factor, with whatever split the scatterer has
  path_marked      q changes with what the relays did to the quanta: the calibration share plus the scatter bench's
                   slope per mark times the change in the mean mark of delivered quanta read on the path bench
Also the meter efficiency from the path bench (for the closure check) and each counter's refusal model from the reader
bench (reported, not a rule).
"""
import json, sys

ARM_PATH = {"H1_double_N": "cal", "H2_changed_order": "order", "H3_changed_depth": "depth", "H4_calibration_path": "cal"}


def main(com_path, out_path):
    com = json.load(open(com_path))
    cal = com["calibration_arm"]
    ra, rb = cal["a"] + cal["refused_A"], cal["b"] + cal["refused_B"]
    q0 = ra / (ra + rb)
    var_q0 = q0 * (1 - q0) / (ra + rb)
    # scatter bench: weighted straight line of P(A) against the programmed mark
    pts = [(int(m), v["to_A"] / (v["to_A"] + v["to_B"]), (v["to_A"] / (v["to_A"] + v["to_B"])) * (v["to_B"] / (v["to_A"] + v["to_B"])) / (v["to_A"] + v["to_B"])) for m, v in com["scatter_bench"].items()]
    w = [1 / s for _, _, s in pts]
    sw, sx, sy = sum(w), sum(wi * m for wi, (m, _, _) in zip(w, pts)), sum(wi * p for wi, (_, p, _) in zip(w, pts))
    sxx, sxy = sum(wi * m * m for wi, (m, _, _) in zip(w, pts)), sum(wi * m * p for wi, (m, p, _) in zip(w, pts))
    det = sw * sxx - sx * sx
    slope, var_slope = (sw * sxy - sx * sy) / det, sw / det
    intercept = (sy - slope * sx) / sw
    chi2 = sum(wi * (p - intercept - slope * m) ** 2 for wi, (m, p, _) in zip(w, pts))
    mean_mark, var_mean_mark = {}, {}
    for name, b in com["path_bench"].items():
        n = sum(b["marks_of_delivered"].values())
        mean = sum(int(k) * v for k, v in b["marks_of_delivered"].items()) / n
        mean_mark[name] = mean
        var_mean_mark[name] = sum(v * (int(k) - mean) ** 2 for k, v in b["marks_of_delivered"].items()) / n / n
    delivered = sum(b["delivered"] for b in com["path_bench"].values())
    hits = sum(b["meter_hits"] for b in com["path_bench"].values())
    eta = hits / delivered
    out = {"study": "LAW-0032", "agent": "B", "kind": "frozen forecasts of Agent B's rules from public commissioning records",
           "observable": "routed share q = r_A / (r_A + r_B) per held arm", "arms": list(ARM_PATH),
           "calibration_share": {"q": q0, "sd": var_q0 ** 0.5, "routed": ra + rb},
           "scatter_bench_line": {"intercept": intercept, "slope_per_mark": slope, "sd_slope": var_slope ** 0.5, "chi2_on_5_dof": chi2},
           "mean_mark_of_delivered": mean_mark, "transmission": {k: b["delivered"] / b["issued"] for k, b in com["path_bench"].items()},
           "meter_efficiency": {"value": eta, "sd": (eta * (1 - eta) / delivered) ** 0.5},
           "reader_bench": {c: {"refused_per_delivery": v["refused_" + c] / v["issued"], "ticks_per_delivery": v["ticks_" + c] / v["issued"]} for c, v in com["reader_bench"].items()},
           "rules": {"unit_balance": {}, "fitted_balance": {}, "path_marked": {}}}
    for arm, path in ARM_PATH.items():
        dm = mean_mark[path] - mean_mark["cal"]
        out["rules"]["unit_balance"][arm] = {"q": 0.5, "var": 0.0}
        out["rules"]["fitted_balance"][arm] = {"q": q0, "var": var_q0}
        out["rules"]["path_marked"][arm] = {"q": q0 + slope * dm, "var": var_q0 + dm * dm * var_slope + (slope ** 2) * (var_mean_mark[path] + var_mean_mark["cal"]) * (path != "cal"),
                                            "change_in_mean_mark": dm}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
