"""Transfer a seven-run calibration to the measured gradients of nine runs.

The only inputs are the down-polarity fitted ratios and UP field commissioning.
The outputs contain no UP frequency ratio, fitted UP slope, or score.
"""
import csv
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
RSTAR = 3.84
MODELS = {"signed_height": -1, "equal_sampling": 0, "same_slope": 1}


def load(file):
    with (ROOT / file).open() as f:
        return list(csv.DictReader(f))


def quantities(state, n):
    ratio = state[:n]
    field, gradient, transverse = state[n:].reshape(3, -1)
    x = 1000 * gradient / field
    y = 1e6 * (ratio / RSTAR - 1) - 5e5 * transverse[:n] / field[:n] ** 2
    xd, xu = x[:n], x[n:]
    x0 = xd - xd.mean()
    slope = x0 @ (y - y.mean()) / (x0 @ x0)
    offset = y.mean() - slope * xd.mean()
    return slope, offset, xu, y - (offset + slope * xd)


def vectors(state, n, mode):
    slope, _, xu, _ = quantities(state, n)
    pred_slope = mode * slope
    return np.r_[pred_slope, pred_slope * (xu - xu.mean()), pred_slope * np.ptp(xu)]


def main():
    down, up = load("calibration.csv"), load("acquisition.csv")
    n, total = len(down), len(down + up)
    assert (n, total) == (7, 16) and all("ratio" not in row for row in up)
    state = np.r_[[float(row["ratio"]) for row in down],
                  *[[float(row[key]) for row in down + up]
                    for key in ("B_nT", "gradient_pT_cm", "BT2_nT2")]]
    field = state[n:n + total]
    slope, offset, xu, residual = quantities(state, n)
    count_var = (1e6 / RSTAR)**2 * ((1.5e-6)**2 + (0.5e-6)**2 / 3)
    residual_var = float(residual @ residual / (n - 2))
    extra_var = max(0., residual_var - count_var - np.mean((slope * 8000 / field[:n])**2))
    scales = np.r_[np.full(n, math.sqrt(count_var + extra_var) * RSTAR / 1e6),
                   np.full(total, .005 / math.sqrt(3)), np.full(total, .5 / math.sqrt(3)),
                   np.full(total, .05 / math.sqrt(3))]
    eps = np.r_[np.full(n, 1e-7), np.full(total, .001), np.full(total, .01), np.full(total, .001)]
    base_cov = np.diag(scales**2)
    gslice = slice(n + total, n + 2 * total)
    base_cov[gslice, gslice] += 64 * np.eye(total)
    for i, stop, se in [(0, n, .7), (n, total, .5)]:
        ids = np.arange(n + 2 * total + i, n + 2 * total + stop)
        base_cov[np.ix_(ids, ids)] += se**2
    labels = [row["run"] for row in up]
    info = {"type": "retrospective fitted ratios; before independent evaluation",
            "unit_reference_ratio": RSTAR, "train_runs": [r["run"] for r in down], "test_runs": labels,
            "vector_order": ["slope_cm_in_fixed_R_units"] + labels + ["highest_minus_lowest_gradient_ppm"],
            "extrema": [labels[int(np.argmax(xu))], labels[int(np.argmin(xu))]],
            "down_calibration": {"intercept_ppm": float(offset), "slope_cm_in_fixed_R_units": float(slope),
                                 "effective_height_cm": float(-slope / (1 + offset / 1e6)),
                                 "fit_residual_SE_ppm": math.sqrt(residual_var),
                                 "extra_scatter_ppm": math.sqrt(extra_var)}, "models": {}}
    for name, mode in MODELS.items():
        pred = vectors(state, n, mode)
        jac = np.empty((len(pred), len(state)))
        for i, step in enumerate(eps):
            offset_state = np.zeros_like(state)
            offset_state[i] = step
            jac[:, i] = (vectors(state + offset_state, n, mode) -
                         vectors(state - offset_state, n, mode)) / (2 * step)
        cov = jac @ base_cov @ jac.T
        info["models"][name] = {"slope_cm_in_fixed_R_units": float(pred[0]),
                               "centered_ppm": dict(zip(labels, pred[1:-1], strict=True)),
                               "high_minus_low_ppm": float(pred[-1]),
                               "forecast_only_standard_errors": np.sqrt(np.maximum(0, np.diag(cov))).tolist(),
                               "forecast_only_covariance": cov.tolist()}
    (ROOT / "forecasts.json").write_text(json.dumps(info, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
