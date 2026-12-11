"""Freeze comparison evaluator. This module is used only after prediction."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

from predict import hazard, write

RIVALS = ("tagged", "pooled", "order")


def between_worlds(rows, reference, changed, tolerance):
    left, right = (next(row for row in rows if row["world"] == key) for key in (reference, changed))
    return {
        "proper_interval_ratio": right["true_interval"] / left["true_interval"],
        "identical_tagged_predictions": left["predictions"]["tagged"] == right["predictions"]["tagged"],
        "identical_pooled_predictions": left["predictions"]["pooled"] == right["predictions"]["pooled"],
        "a_observed_fractional_change": right["observed"]["cycles"] / left["observed"]["cycles"] - 1,
        "b_observed_fractional_change": right["observed"]["hazard"] / left["observed"]["hazard"] - 1,
        "compatible_with_shared_prediction": {
            name: max(left["observed"][name], right["observed"][name]) * (1 - tolerance)
            <= min(left["observed"][name], right["observed"][name]) * (1 + tolerance)
            for name in ("cycles", "hazard")
        },
    }


def verify_data(public, truth, calls, design):
    tolerance = design["relative_tolerance"]
    rows = []
    for issued in public["routes"]:
        key = issued["id"]
        raw = truth[key]
        expected = calls["calls"][key]
        observed = {
            "cycles": raw["cycles"], "survived": raw["survived"], "trials": raw["trials"],
            "hazard": hazard(raw["survived"], raw["trials"]),
        }
        errors = {
            model: {
                name: expected[model][name] / observed[name] - 1.0
                for name in ("cycles", "hazard")
            } for model in RIVALS if "refused" not in expected
        }
        rows.append({
            "id": key, "world": raw["world"], "true_interval": raw["route_interval_units"],
            "observed": observed, "predictions": expected, "relative_errors": errors,
            "joint_pass": {
                model: model in errors and max(map(abs, errors[model].values())) <= tolerance
                for model in RIVALS
            },
        })

    groups = {
        name: [r for r in rows if r["world"].startswith(name + "-")]
        for name in ("primary", "pool", "density", "shape", "shared-clock")
    }
    pass_counts = {
        group: {model: sum(r["joint_pass"][model] for r in group_rows) for model in RIVALS}
        for group, group_rows in groups.items()
    }
    a, b = (
        [r for r in groups["primary"] if r["world"] == "primary-" + side]
        for side in ("A", "B")
    )
    metric_ratio = b[0]["true_interval"] / a[0]["true_interval"]
    predicted_ratio = {
        model: mean(r["predictions"][model]["route_interval_units"] for r in b) /
        mean(r["predictions"][model]["route_interval_units"] for r in a) for model in RIVALS
    }
    pair_checks = {
        key: between_worlds(groups[key], key + "-reference", key + "-changed", tolerance)
        for key in ("density", "shape", "shared-clock")
    }
    pool = between_worlds(groups["pool"], "pool-varied", "pool-flat", tolerance)
    assert pool["identical_pooled_predictions"]
    assert not all(pool["compatible_with_shared_prediction"].values())
    for label, record in pair_checks.items():
        assert record["identical_tagged_predictions"], label
        assert not any(record["compatible_with_shared_prediction"].values()), label
    assert len(pair_checks) == design["adversarial_pairs"]
    assert len(rows) == 12
    assert pass_counts["primary"]["tagged"] == design["primary_expected_joint_pass"]
    assert pass_counts["primary"]["order"] < len(groups["primary"])
    assert pass_counts["pool"]["tagged"] == design["pool_expected_tagged_pass"]
    assert abs(predicted_ratio["tagged"] / metric_ratio - 1) <= tolerance
    worst = {
        name: max(abs(r["relative_errors"]["tagged"][name]) for r in groups["primary"])
        for name in ("cycles", "hazard")
    }
    return {
        "issued": len(rows), "primary_relative_threshold": tolerance,
        "joint_pass_counts": pass_counts, "primary_worst_tagged_relative_error": worst,
        "primary_true_ratio": metric_ratio, "primary_predicted_ratio": predicted_ratio,
        "pooled_counterexample": pool, "exact_record_pairs": pair_checks, "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    for arg in ("design", "public", "truth", "seed", "commitment", "forecasts", "forecasts_hash", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    read = lambda p: json.loads(p.read_text())
    commitment = read(args.commitment)
    for key, file in (("data", args.public), ("truth", args.truth), ("seed", args.seed)):
        assert hashlib.sha256(file.read_bytes()).hexdigest() == commitment[key], key
    assert hashlib.sha256(args.forecasts.read_bytes()).hexdigest() == args.forecasts_hash.read_text().split()[0]
    result = verify_data(read(args.public), read(args.truth), read(args.forecasts), read(args.design))
    write(args.output, result)
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, sort_keys=True))


if __name__ == "__main__":
    main()
