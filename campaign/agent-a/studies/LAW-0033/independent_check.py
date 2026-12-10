#!/usr/bin/env python3
import json
import math
import pathlib
import sys


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    x = json.loads((root / "source_values.json").read_text())
    p = x["constants_and_geometry"]
    reported = x["observations_in_1e_minus_18"]

    c2 = p["c_m_per_s_exact"] * p["c_m_per_s_exact"]
    stage = p["mean_g_m_per_s2"] * p["laser_stage_height_m"] / c2 * 1e18
    rel_var = (
        (p["mean_g_standard_uncertainty_m_per_s2"] / p["mean_g_m_per_s2"]) ** 2
        + (p["laser_stage_height_standard_uncertainty_m"] / p["laser_stage_height_m"]) ** 2
    )
    stage_u = stage * math.sqrt(rel_var)
    rounding_ok = abs(stage - reported["independent_stage_prediction"]) <= 0.05
    uncertainty_rounding_ok = abs(stage_u - reported["independent_stage_standard_uncertainty"]) <= 0.05
    out = {
        "recomputed_stage_1e_minus_18": stage,
        "recomputed_stage_standard_uncertainty_1e_minus_18": stage_u,
        "reported_stage_1e_minus_18": reported["independent_stage_prediction"],
        "reported_stage_standard_uncertainty_1e_minus_18": reported[
            "independent_stage_standard_uncertainty"
        ],
        "reported_rounding_matches": rounding_ok,
        "uncertainty_rounding_matches": uncertainty_rounding_ok,
        "pass": rounding_ok and uncertainty_rounding_ok,
    }
    json.dump(out, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if out["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
