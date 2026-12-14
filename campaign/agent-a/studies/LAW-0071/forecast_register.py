"""Select the predicted first nonzero signal on each issued probe channel."""

import argparse
import json
from pathlib import Path

TAPS = ("near_forward", "near_return", "far_forward", "far_return")


def first_readings(data):
    output = {}
    for case_id, case in data["cases"].items():
        rows = [case["observations"][mark] for mark in case["marks"]]
        evidence = {}
        for tap in TAPS:
            evidence[tap] = next(([rank, row[tap]] for rank, row in enumerate(rows)
                                  if row[tap][0] != "0"), None)
        output[case_id] = evidence
    return {
        "columns": ["witness_rank", ["momentum", "energy", "phase_delta", "log_survival_delta",
                                     "plus_x_angle", "minus_x_angle"]],
        "cases": output,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("register", type=Path)
    args = parser.parse_args()
    result = first_readings(json.loads(args.predictions.read_text()))
    with args.register.open("x") as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write("\n")
