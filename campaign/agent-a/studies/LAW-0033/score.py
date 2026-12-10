#!/usr/bin/env python3
import json
import math
import pathlib
import sys


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    src = json.loads((root / "source_values.json").read_text())
    o = src["observations_in_1e_minus_18"]
    g = src["constants_and_geometry"]

    residual = o["clock_redshift"] - o["independent_stage_prediction"]
    sigma_residual = math.hypot(
        o["clock_redshift_standard_uncertainty"],
        o["independent_stage_standard_uncertainty"],
    )
    primary_z = residual / sigma_residual

    return_sigma = math.hypot(
        o["same_height_systematic_uncertainty"],
        o["same_height_statistical_uncertainty"],
    )
    return_z = o["same_height_beat"] / return_sigma

    height_delta = g["gnss_height_m"] - g["laser_stage_height_m"]
    height_sigma = math.hypot(
        g["gnss_height_standard_uncertainty_m"],
        g["laser_stage_height_standard_uncertainty_m"],
    )
    height_z = height_delta / height_sigma
    zero_rival_z = o["clock_redshift"] / o["clock_redshift_standard_uncertainty"]

    sensitivity = {}
    for rho in src["covariance"]["sensitivity_rho"]:
        variance = (
            o["clock_redshift_standard_uncertainty"] ** 2
            + o["independent_stage_standard_uncertainty"] ** 2
            - 2
            * rho
            * o["clock_redshift_standard_uncertainty"]
            * o["independent_stage_standard_uncertainty"]
        )
        sensitivity[str(rho)] = residual / math.sqrt(variance)

    checks = {
        "candidate_residual_within_3sigma": abs(primary_z) <= 3.0,
        "same_height_control_within_3sigma": abs(return_z) <= 3.0,
        "independent_height_readers_within_3sigma": abs(height_z) <= 3.0,
        "zero_redshift_rejected_above_5sigma": abs(zero_rival_z) > 5.0,
    }
    out = {
        "study": "LAW-0033",
        "kind": src["kind"],
        "denominators": src["denominators"],
        "primary": {
            "signed_residual_1e_minus_18": residual,
            "combined_standard_uncertainty_1e_minus_18": sigma_residual,
            "z": primary_z,
        },
        "controls": {
            "same_height": {
                "value_1e_minus_18": o["same_height_beat"],
                "combined_standard_uncertainty_1e_minus_18": return_sigma,
                "z": return_z,
            },
            "height_cross_check": {
                "gnss_minus_laser_m": height_delta,
                "combined_standard_uncertainty_m": height_sigma,
                "z": height_z,
            },
        },
        "rival": {"no_redshift_z": zero_rival_z},
        "rho_sensitivity_primary_z": sensitivity,
        "checks": checks,
        "verdict": "PASS-CANDIDATE" if all(checks.values()) else "FAIL-CANDIDATE",
    }
    json.dump(out, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
