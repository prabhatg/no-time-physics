"""LAW-0059, finite dual-receiver relay simulation.

Run issue, forecast, and score in order. Forecast reads public.json only.
The seed and thresholds were frozen before the score.
"""
import argparse
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 590039
BASE = 40_000
REPEATS = 32
CALIBRATIONS = 16
MIN_PASSES = 30
TOL = 0.01
TRIALS = 4_000_000
LOW = (BASE, BASE)
HIGH = (41_600, 41_600)
SHAPE = (25_600, 57_600)
COMMON = 1.04


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def joined_receipts(rng, emitted, p, q):
    # Equivalent to visiting each null relay once and independently sampling
    # two receiver flags on its tagged emission. The join gives n_ab.
    ab, a_only, b_only, _ = map(int, rng.multinomial(
        emitted, (p * q, p * (1 - q), (1 - p) * q, (1 - p) * (1 - q))
    ))
    return {"a": ab + a_only, "b": ab + b_only, "ab": ab}


def route_receipts(rng, traversals, reference=False, dark=False):
    receivers = []
    for direction, count in enumerate(traversals):
        p, q = (0.80, 0.78) if reference else rng.uniform(0.62, 0.86, size=2)
        if dark and direction == 0:
            p = 0.0
        receivers.append(joined_receipts(rng, count, p, q))
    return receivers


def target_ratio(traversals):
    # Evaluator's flat 1+1 embedding. The estimator never calls this.
    return math.sqrt(traversals[0] * traversals[1]) / BASE


def clock_readings(rng, traversals, gains):
    interval = target_ratio(traversals)
    return {
        "cycles": float(rng.normal(1000 * interval * gains[0], 0.2)),
        "survived": int(rng.binomial(TRIALS, math.exp(-0.18 * interval * gains[1]))),
        "issued": TRIALS,
    }


def issue(folder):
    rng = np.random.default_rng(SEED)
    calibration = [
        {"receipts": route_receipts(rng, LOW, reference=True),
         "clocks": clock_readings(rng, LOW, (1.0, 1.0))}
        for _ in range(CALIBRATIONS)
    ]
    receipts, clocks, vault, pairs = {}, {}, {}, []

    def record(kind, traversals, emitted_record, clock_record):
        run_id = rng.bytes(10).hex()
        if run_id in vault:
            raise RuntimeError("Duplicate opaque id")
        receipts[run_id] = deepcopy(emitted_record)
        clocks[run_id] = deepcopy(clock_record)
        vault[run_id] = {"family": kind, "interval": target_ratio(traversals)}
        return run_id

    for _ in range(REPEATS):
        # Geometry and clock-gain worlds have the same two distributions of
        # target-clock readings. Use one draw for the exact comparison.
        common_clocks = clock_readings(rng, HIGH, (1.0, 1.0))
        low_record = route_receipts(rng, LOW)
        geometry = record("geometry", HIGH, route_receipts(rng, HIGH), common_clocks)
        shifted = record("shared_gain", LOW, low_record, common_clocks)
        pairs.append({"kind": "clock_only", "ids": [geometry, shifted]})

        # In the larger route an upstream shutter drops the extra relay
        # emissions before either receiver sees them. Both clock laws match
        # the smaller, gain-shifted world. Couple the surviving marks.
        suppressed = record("upstream_suppression", HIGH, low_record, common_clocks)
        pairs.append({"kind": "whole_record", "ids": [suppressed, shifted]})

        record("equal_sum_shape", SHAPE, route_receipts(rng, SHAPE),
               clock_readings(rng, SHAPE, (1.0, 1.0)))
        record("differential_gain", LOW, route_receipts(rng, LOW),
               clock_readings(rng, LOW, (1.04, 0.98)))
        record("zero_overlap", LOW, route_receipts(rng, LOW, dark=True),
               clock_readings(rng, LOW, (1.0, 1.0)))

    public = {"calibration": calibration, "receipts": receipts}
    write(folder / "public.json", public)
    write(folder / "vault.json", {"clocks": clocks, "routes": vault, "pairs": pairs})


def count_estimators(directions):
    if any(row["ab"] == 0 for row in directions):
        return None
    left, right = [
        (row["a"] + 1) * (row["b"] + 1) / (row["ab"] + 1) - 1
        for row in directions
    ]
    return {
        "joined_product": math.sqrt(left * right),
        "joined_sum": (left + right) / 2,
        "single_receiver": math.sqrt(directions[0]["a"] * directions[1]["a"]),
    }


def clock_hazard(record):
    return -math.log(record["survived"] / record["issued"])


def forecast(folder):
    public = read(folder / "public.json")
    # Forecast receives only held-route receipts. Short-route calibrations
    # include both independently observed target clocks.
    stats = [count_estimators(row["receipts"]) for row in public["calibration"]]
    if any(row is None for row in stats):
        raise ValueError("Reference calibration has zero overlap")
    scales = {key: mean(row[key] for row in stats) for key in stats[0]}
    cycles = mean(row["clocks"]["cycles"] for row in public["calibration"])
    hazard = mean(clock_hazard(row["clocks"]) for row in public["calibration"])
    calls = {}
    for run_id, record in public["receipts"].items():
        estimates = count_estimators(record)
        if estimates is None:
            calls[run_id] = {"refused": "zero joined receipt count"}
            continue
        ratios = {key: value / scales[key] for key, value in estimates.items()}
        x = ratios["joined_product"]
        calls[run_id] = {"ratios": ratios, "cycles": cycles * x, "hazard": hazard * x}
    write(folder / "forecasts.json", {"calls": calls, "public_sha256": digest(folder / "public.json")})


def rel(prediction, truth):
    return prediction / truth - 1


def score(folder):
    public, vault, forecast_record = (read(folder / name) for name in
                                       ("public.json", "vault.json", "forecasts.json"))
    if forecast_record["public_sha256"] != digest(folder / "public.json"):
        raise ValueError("Issued public packet changed after forecast")
    calls = forecast_record["calls"]
    assert calls.keys() == vault["routes"].keys() == public["receipts"].keys()
    details, families = {}, {}
    for run_id, route in vault["routes"].items():
        observed, call = vault["clocks"][run_id], calls[run_id]
        row = {"family": route["family"], "interval": route["interval"]}
        if "refused" in call:
            row["refused"] = call["refused"]
        else:
            clock_b = clock_hazard(observed)
            gain_a = observed["cycles"] / call["cycles"]
            row["witness_error"] = {key: rel(x, route["interval"])
                                    for key, x in call["ratios"].items()}
            row["clock_error"] = {"cycles": rel(call["cycles"], observed["cycles"]),
                                  "hazard": rel(call["hazard"], clock_b)}
            row["shared_gain_inferred_from_A"] = gain_a
            row["B_error_after_A_gain"] = rel(call["hazard"] * gain_a, clock_b)
        details[run_id] = row
        families.setdefault(route["family"], []).append(row)

    summary = {}
    for family, rows in families.items():
        live = [row for row in rows if "refused" not in row]
        ratios = ("joined_product", "joined_sum", "single_receiver")
        summary[family] = {
            "issued": len(rows),
            "refused": len(rows) - len(live),
            "witness_passes": {key: sum(abs(row["witness_error"][key]) <= TOL for row in live)
                               for key in ratios},
            "max_witness_error": max((abs(row["witness_error"]["joined_product"]) for row in live),
                                     default=None),
            "both_nominal_clocks_pass": sum(all(abs(error) <= TOL for error in row["clock_error"].values())
                                            for row in live),
            "common_shift_detected": sum(all(error < -TOL for error in row["clock_error"].values())
                                         for row in live),
            "B_passes_after_A_gain": sum(abs(row["B_error_after_A_gain"]) <= TOL for row in live),
        }

    pair_checks = {"clock_only": [], "whole_record": []}
    for pair in vault["pairs"]:
        high_id, low_id = pair["ids"]
        hi, lo = (vault["routes"][x]["interval"] for x in pair["ids"])
        clocks_equal = vault["clocks"][high_id] == vault["clocks"][low_id]
        receipts_equal = public["receipts"][high_id] == public["receipts"][low_id]
        high_call, low_call = calls[high_id], calls[low_id]
        witness_correct = all(abs(details[x]["witness_error"]["joined_product"]) <= TOL
                              for x in pair["ids"])
        checks = {
            "clocks_equal": clocks_equal,
            "receipts_equal": receipts_equal,
            "calls_equal": high_call == low_call,
            "disjoint_interval_bands": hi * (1 - TOL) > lo * (1 + TOL),
            "both_witness_calls_correct": witness_correct,
        }
        pair_checks[pair["kind"]].append(checks)

    split = sum(row["clocks_equal"] and row["disjoint_interval_bands"]
                and row["both_witness_calls_correct"] for row in pair_checks["clock_only"])
    collisions = sum(row["clocks_equal"] and row["receipts_equal"] and row["calls_equal"]
                     and row["disjoint_interval_bands"] for row in pair_checks["whole_record"])
    checks = {
        "crossed_clock_pairs_separated": split >= MIN_PASSES,
        "geometry_forecast": summary["geometry"]["both_nominal_clocks_pass"] >= MIN_PASSES,
        "equal_sum_shape_forecast": (
            summary["equal_sum_shape"]["witness_passes"]["joined_product"] >= MIN_PASSES
            and summary["equal_sum_shape"]["both_nominal_clocks_pass"] >= MIN_PASSES
            and summary["equal_sum_shape"]["witness_passes"]["joined_sum"] <= REPEATS - MIN_PASSES
        ),
        "common_gain_detected_and_transferred": (
            summary["shared_gain"]["common_shift_detected"] >= MIN_PASSES
            and summary["shared_gain"]["B_passes_after_A_gain"] >= MIN_PASSES
        ),
        "differential_gain_breaks_transfer": (
            summary["differential_gain"]["B_passes_after_A_gain"] <= REPEATS - MIN_PASSES
        ),
        "upstream_collision_exact": collisions == REPEATS,
        "zero_overlap_refused": summary["zero_overlap"]["refused"] == REPEATS,
    }
    result = {"verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks,
              "families": summary, "exact_clock_pairs_separated": split,
              "exact_whole_record_collisions": collisions,
              "public_sha256": digest(folder / "public.json"),
              "vault_sha256": digest(folder / "vault.json"),
              "forecasts_sha256": digest(folder / "forecasts.json")}
    write(folder / "score.json", {**result, "routes": details, "pair_checks": pair_checks})
    print(json.dumps(result, indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("issue", "forecast", "score"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.stage == "issue":
        args.directory.mkdir()
    {"issue": issue, "forecast": forecast, "score": score}[args.stage](args.directory)


if __name__ == "__main__":
    main()
