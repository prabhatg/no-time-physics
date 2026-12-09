#!/usr/bin/env python3
"""Infer the public LAW-0026 source mixture from destructive commissioning."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from model import infer_weights


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="commissioning.json")
    ap.add_argument("--output", default="calibration.json")
    args = ap.parse_args()
    raw = Path(args.input).read_bytes()
    commissioning = json.loads(raw)
    weights, covariance = infer_weights(commissioning)
    out = {
        "study": "LAW-0026",
        "status": "pre-forecast calibration",
        "commissioning_sha256": hashlib.sha256(raw).hexdigest(),
        "source_weights": weights,
        "source_weight_covariance": covariance.tolist(),
        "pointer_efficiency": commissioning["pure_route_pointer_calibration"]["efficiency"],
        "pointer_conditional_wrong_bin": commissioning["pure_route_pointer_calibration"]["conditional_wrong_bin"],
        "calorimeter": commissioning["calorimeter"],
        "endpoint_ruler": commissioning["endpoint_ruler"],
        "units": "weights dimensionless; ruler metres; heat k_B T per issued preparation",
        "denominator": "both 20,000-shot commissioning cohorts retain misses"
    }
    Path(args.output).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

