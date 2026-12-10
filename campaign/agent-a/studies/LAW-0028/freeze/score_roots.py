#!/usr/bin/env python3
"""Independent scorer for extracted cancellation roots."""
import json
import math
import pathlib
import sys

Z99 = 2.5758293035489004

def overlap(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])

def score(forecast, observed):
    rows = observed.get("rows", [])
    by_id = {int(r["measurement_id"]): r for r in rows}
    if sorted(by_id) != list(range(1, 8)) or len(rows) != 7:
        return {"verdict": "INVALID", "reason": "requires exactly rows 1..7"}
    def root(i): return float(by_id[i]["zero_crossing_mhz"])*1000.0
    def u(i):
        r=by_id[i]
        return 1000.0*math.hypot(float(r["stat_mhz"]), float(r["thermal_sys_mhz"]))
    def contrast(i,j):
        d=root(i)-root(j); hw=Z99*math.hypot(u(i),u(j))
        return d,[d-hw,d+hw],hw
    primary, p_int, p_hw = contrast(7,5)
    reverse, r_int, r_hw = contrast(3,1)
    anchor=[root(5)-Z99*u(5),root(5)+Z99*u(5)]
    cand=forecast["candidate_primary_f7_minus_f5_khz"]
    return {
      "verdict": "PASS" if overlap(p_int,cand) else "FAIL_CANDIDATE",
      "primary_f7_minus_f5_khz": primary,
      "primary_observed_99_khz": p_int,
      "primary_halfwidth_khz": p_hw,
      "candidate_band_khz": cand,
      "candidate_overlap": overlap(p_int,cand),
      "fundamental_only_rival": "REJECTED" if not (p_int[0] <= 0 <= p_int[1]) else "SURVIVES",
      "two_harmonic_overlap": overlap(p_int,forecast["rival_two_harmonic_primary_khz"]),
      "reversal_f3_minus_f1_khz": reverse,
      "reversal_observed_99_khz": r_int,
      "reversal_halfwidth_khz": r_hw,
      "reversal_control_overlap": overlap(r_int,forecast["candidate_reversal_f3_minus_f1_khz"]),
      "anchor_f5_observed_99_khz": anchor,
      "anchor_candidate_overlap": overlap(anchor,forecast["candidate_anchor_f5_khz"]),
      "anchor_fundamental_overlap": overlap(anchor,forecast["rival_fundamental_only_anchor_f5_khz"]),
      "retained_rows": 7,
      "units": "kHz"
    }

if __name__ == "__main__":
    root=pathlib.Path(__file__).resolve().parent
    f=json.loads((root/"forecast.json").read_text())
    o=json.loads(pathlib.Path(sys.argv[1]).read_text())
    print(json.dumps(score(f,o),sort_keys=True,indent=2))
