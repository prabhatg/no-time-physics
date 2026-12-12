"""Publish the exact first two observation marks without opening targets."""

import argparse
import json
from pathlib import Path

from predict import PORTS


def register(predictions):
    return {
        "columns": ["momentum", "energy", "phase_delta", "log_survival_delta",
                    "plus_x_angle", "minus_x_angle"],
        "cases": {
            case_id: [{"mark": mark, "ports": {p: case["observations"][mark]["outgoing"][p] for p in PORTS}}
                      for mark in case["order"][:2]]
            for case_id,case in predictions["cases"].items()
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("register", type=Path)
    args = parser.parse_args()
    report = register(json.loads(args.predictions.read_text()))
    with args.register.open("x") as out:
        json.dump(report,out,sort_keys=True,separators=(",",":"))
        out.write("\n")
