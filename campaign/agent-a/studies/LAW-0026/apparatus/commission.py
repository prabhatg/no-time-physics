#!/usr/bin/env python3
"""Independent destructive commissioning acquisition; imports no predictor."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

WEIGHTS = np.asarray([0.31, 0.42, 0.27])
EFF = 0.970
WRONG = 0.006
N = 20_000


def seed(label: str) -> int:
    return int.from_bytes(hashlib.sha256(label.encode()).digest()[:16], "big")


def acquire(which: str) -> dict:
    rng = np.random.default_rng(seed("no-time-physics|LAW-0026|commissioning-v1|" + which))
    route = rng.choice(3, N, p=WEIGHTS)
    ideal_late = (route == 0) if which == "fifth" else (route != 2)
    detected = rng.random(N) < EFF
    flip = rng.random(N) < WRONG
    read_late = np.logical_xor(ideal_late, flip)
    late = int(np.sum(detected & read_late))
    early = int(np.sum(detected & ~read_late))
    missing = int(np.sum(~detected))
    return {"issued": N, "late": late, "early": early, "missing": missing}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="commissioning.json")
    args = ap.parse_args()
    data = {
        "study": "LAW-0026",
        "status": "public commissioning; not held",
        "units": "counts per issued preparation",
        "fifth_only": acquire("fifth"),
        "sixth_only": acquire("sixth"),
        "pure_route_pointer_calibration": {"efficiency": EFF, "conditional_wrong_bin": WRONG},
        "calorimeter": {"Q0_kBT_per_issue": 0.0, "xi": 1.0, "calibration_sigma": 0.0015,
                          "held_sigma_target": 0.0025},
        "endpoint_ruler": {"expected_m": 2.950891, "one_read_sigma_m": 0.0015,
                            "missing_probability": 0.004},
        "provenance": "deterministic public domain-separated commissioning seeds"
    }
    Path(args.output).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

