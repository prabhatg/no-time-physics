"""Join frozen readouts to the sealed continuum benchmark and bypass labels."""

import argparse
import json
from pathlib import Path

CLOCKS = {"phase_delta": 0.02, "hazard_delta": 0.02}
ANGLES = ["scalar", "lapse", "spin_two"]
FINE = "0.5"
COARSE = "1"


def error(forecast, target):
    return abs(forecast - target) / abs(target) if target else abs(forecast)


def check_pair(witness):
    def readings(world):
        actual = world["true"]
        primary = [value + shift for value, shift in zip(actual, world["primary_offsets"], strict=True)]
        return primary, actual[-1] + world["angle_witness_offset"]

    nominal, nominal_angle = readings(witness["nominal"])
    clean, clean_angle = readings(witness["rival_clean_witness"])
    contaminated, contaminated_angle = readings(witness["rival_co_response"])
    truth_halved = all(
        2 * rival == original and original != 0
        for original, rival in zip(witness["nominal"]["true"], witness["rival_clean_witness"]["true"],
                                   strict=True)
    )
    return {
        "primary_readouts_match": nominal == clean == contaminated,
        "independent_angle_separates": nominal_angle != clean_angle,
        "full_readouts_match_under_co_response": (nominal, nominal_angle) == (contaminated, contaminated_angle),
        "hidden_readouts_exactly_halved": truth_halved,
    }


def score(predictions, vault):
    fine, coarse = (predictions["grids"][grid]["cases"] for grid in (FINE, COARSE))
    if not fine.keys() == coarse.keys() == vault.keys():
        raise ValueError("Frozen and issued case IDs differ")
    positive, zero, groups, bypass = {}, {}, {}, {}
    for case_id, predicted in fine.items():
        target, coarse_case = vault[case_id], coarse[case_id]
        positive_source = target["assembly_count"] > 0
        limits = CLOCKS if positive_source else dict.fromkeys(CLOCKS, 1e-12)
        angle_limit = 0.03 if positive_source else 1e-12
        clocks = {channel: error(predicted[channel], target[channel]) for channel in CLOCKS}
        angles = {model: error(predicted["angles"][model], target["angle"]) for model in ANGLES}
        changes = {channel: error(coarse_case[channel] - predicted[channel] + target[channel], target[channel])
                   for channel in CLOCKS}
        changes["angle"] = error(coarse_case["angles"]["spin_two"] - predicted["angles"]["spin_two"]
                                 + target["angle"], target["angle"])
        row = {
            "clock_errors": clocks,
            "angle_errors": angles,
            "survival_error": error(predicted["survival"], target["survival"]),
            "clock_pass": {channel: clocks[channel] <= limit for channel, limit in limits.items()},
            "angle_pass": {model: angles[model] <= angle_limit for model in ANGLES},
            "refinement_changes": changes,
            "inventory_pass": predicted["stored_energy"] == 2 * target["assembly_count"]
            and predicted["stored_momentum"] == [0, 0, 0],
        }
        (positive if positive_source else zero)[case_id] = row
        groups.setdefault(target["reflection_group"], []).append(predicted)
        if "bypass" in target:
            bypass[case_id] = check_pair(target["bypass"])
    if any(len(pair) != 2 for pair in groups.values()):
        raise ValueError("Expected exactly two reflections in each group")
    reflection = max(
        max(abs(p["angles"]["spin_two"] + q["angles"]["spin_two"]),
            *(abs(p[channel] - q[channel]) for channel in CLOCKS))
        for p, q in groups.values()
    )
    audits = {grid: data["audit"] for grid, data in predictions["grids"].items()}
    summary = {
        "positive_cases": len(positive),
        "zero_cases": len(zero),
        "positive_clock_passes": {channel: sum(row["clock_pass"][channel] for row in positive.values())
                                  for channel in CLOCKS},
        "positive_angle_passes": {model: sum(row["angle_pass"][model] for row in positive.values())
                                  for model in ANGLES},
        "zero_joint_passes": sum(all(row["clock_pass"].values()) and all(row["angle_pass"].values())
                                 for row in zero.values()),
        "max_positive_clock_error": {channel: max(row["clock_errors"][channel] for row in positive.values())
                                     for channel in CLOCKS},
        "max_positive_spin_two_angle_error": max(row["angle_errors"]["spin_two"] for row in positive.values()),
        "max_positive_survival_error": max(row["survival_error"] for row in positive.values()),
        "max_refinement_changes": {channel: max(row["refinement_changes"][channel] for row in positive.values())
                                   for channel in (*CLOCKS, "angle")},
        "inventory_passes": sum(row["inventory_pass"] for row in (*positive.values(), *zero.values())),
        "reflection_pairs": len(groups),
        "max_absolute_reflection_residual": reflection,
        "bypass_pairs": len(bypass),
        "bypass_passes": sum(all(pair.values()) for pair in bypass.values()),
        "flux_audit": audits,
    }
    summary["registered_discrimination_pass"] = (
        len(positive) == 48 and len(zero) == 8 and all(v == 48 for v in summary["positive_clock_passes"].values())
        and summary["positive_angle_passes"] == {"scalar": 0, "lapse": 0, "spin_two": 48}
        and summary["zero_joint_passes"] == 8 and summary["inventory_passes"] == 56
        and max(summary["max_refinement_changes"].values()) <= 0.06
        and summary["bypass_passes"] == len(bypass) == 16 and reflection <= 1e-12
        and all(max(data["max_site_residual"], abs(data["outward_flux"] - 1)) <= 1e-10 for data in audits.values())
    )
    return {"summary": summary, "positive": positive, "zero": zero, "bypass": bypass}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("result", type=Path)
    args = parser.parse_args()
    result = score(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()))
    with args.result.open("x") as out:
        json.dump(result, out, indent=2, sort_keys=True, allow_nan=False)
        out.write("\n")
    print(json.dumps(result["summary"], indent=2, sort_keys=True))
