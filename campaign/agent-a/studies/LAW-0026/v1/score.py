#!/usr/bin/env python3
"""Independent registered scorer; imports predictor equations, never apparatus."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

from model import CELLS, OMITTED, SPIN_CELLS

CUTOFF = 27.68825
SPIN_EFF = 0.980


def observed(held: dict) -> np.ndarray:
    n = held["primary_issued"]
    counts = held["joint_counts"]
    vals = [counts.get(f"{a}_{b}", 0) / n for a, b in CELLS if (a, b) != OMITTED]
    sums = held["spin_signed_sums"]
    vals += [sums.get(f"{a}_{b}", 0) / n for a, b in SPIN_CELLS]
    vals += [held["heat_kBT_per_issue"]]
    return np.asarray(vals, dtype=float)


def sampling_cov(model: dict, n: int, heat_sigma: float) -> np.ndarray:
    values = np.asarray(model["values"], dtype=float)
    labels8 = [cell for cell in CELLS if cell != OMITTED]
    p = values[:8]
    s = values[8:12]
    out = np.zeros((13, 13), dtype=float)
    out[:8, :8] = (np.diag(p) - np.outer(p, p)) / n
    for i, cell_i in enumerate(labels8):
        for j, cell_j in enumerate(SPIN_CELLS):
            same = s[j] if cell_i == cell_j else 0.0
            out[i, 8 + j] = out[8 + j, i] = (same - p[i] * s[j]) / n
    q = model["detail"]["joint"]
    # Cross-cell spin variables are mutually exclusive on one trial.
    for i, cell_i in enumerate(SPIN_CELLS):
        for j, cell_j in enumerate(SPIN_CELLS):
            second = q[f"{cell_i[0]}_{cell_i[1]}"] * SPIN_EFF if i == j else 0.0
            out[8 + i, 8 + j] = (second - s[i] * s[j]) / n
    out[12, 12] = heat_sigma**2
    return out


def quadratic(delta: np.ndarray, cov: np.ndarray) -> float:
    return float(delta @ np.linalg.solve(cov, delta))


def control_checks(held: dict) -> dict:
    result = {}
    for name, item in held["controls"].items():
        if name == "endpoint_ruler":
            z = (item["mean_m"] - 2.950891) / item["sem_m"]
            result[name] = {"z": z, "pass_99": abs(z) <= 2.575829}
        else:
            mean = item["signed_sum"] / item["issued"]
            exp = item["expectation"]
            se = math.sqrt(max(1e-15, (1.0 - exp**2) / item["issued"]))
            z = (mean - exp) / se
            result[name] = {"mean": mean, "z": z, "pass_99": abs(z) <= 2.575829}
    result["heat_precision"] = {"sigma": held["heat_sigma"], "pass": held["heat_sigma"] < 0.003}
    return result


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--held", default="held.json")
    ap.add_argument("--forecast", default="forecast.json")
    ap.add_argument("--output", default="score.json")
    args = ap.parse_args()
    held = json.loads(Path(args.held).read_text())
    forecast = json.loads(Path(args.forecast).read_text())
    obs = observed(held)
    scores = {}
    for name, model in forecast["models"].items():
        pred = np.asarray(model["values"], dtype=float)
        cov = np.asarray(model["calibration_covariance"], dtype=float)
        cov += sampling_cov(model, held["primary_issued"], held["heat_sigma"])
        q = quadratic(obs - pred, cov)
        scores[name] = {"Q": q, "cutoff": CUTOFF, "pass": q <= CUTOFF,
                        "covariance_min_eigenvalue": float(np.linalg.eigvalsh(cov).min())}
    controls = control_checks(held)
    all_controls = all((v.get("pass_99", v.get("pass", False))) for v in controls.values())
    out = {"study": "LAW-0026", "status": "single registered score",
           "forecast_commit": held["forecast_commit"], "observed": obs.tolist(),
           "scores": scores, "controls": controls, "all_controls_pass": all_controls,
           "primary_decision": "pass" if scores["candidate_linked_records"]["pass"] and all_controls else "inconclusive_or_fail"}
    Path(args.output).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

