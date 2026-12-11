"""Frozen candidate. Only calibration, commanded signs and count records enter."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean


def hazard(survivors, trials):
    return -math.log(survivors / trials)


def forecasts(public):
    calibration = public["calibration"]
    reference_count = mean(row["events"] for row in calibration)
    nominal = {
        str(sign): {
            "cycles": mean(row["cycles"] for row in calibration if row["sign"] == sign),
            "hazard": mean(
                hazard(row["survived"], row["trials"])
                for row in calibration if row["sign"] == sign
            ),
        }
        for sign in (-1, 1)
    }
    calls = {}
    for row in public["routes"]:
        counts = row["counts"]
        signs = row["sign"]
        trials = row["trials"]
        if len(counts) != len(signs) or len(counts) != 4 or min(counts) <= 0:
            calls[row["id"]] = {"refused": "invalid or absent gate count"}
            continue
        features = {
            "tagged": [math.sqrt(count / reference_count) for count in counts],
            "pooled": [math.sqrt(mean(counts) / reference_count)] * len(counts),
            "order": [1.0] * len(counts),
        }
        calls[row["id"]] = {}
        for rival, scales in features.items():
            cycles, optical_depth = (
                math.fsum(scale * nominal[str(sign)][observable] for scale, sign in zip(scales, signs))
                for observable in ("cycles", "hazard")
            )
            calls[row["id"]][rival] = {
                "cycles": cycles,
                "hazard": optical_depth,
                "expected_survivors": trials * math.exp(-optical_depth),
                "route_interval_units": math.fsum(scales),
            }
    return {"calibrated_reference_count": reference_count, "nominal": nominal, "calls": calls}


def write(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    write(args.output, forecasts(json.loads(args.public.read_text())))


if __name__ == "__main__":
    main()
