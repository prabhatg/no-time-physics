"""Forecast from closed-word algebra and stabilizers, with no apparatus matrix import."""
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.stats import beta

SETTINGS = ("A0B0", "A0B1", "A1B0", "A1B1")
ROUTES = ("interleaved", "grouped", "commuting", "bypass", "midrecord")
ISSUED = 100_000
ALPHA_CELL, ALPHA_S, ALPHA_CAL = 0.004, 0.004, 0.002
CHSH = np.array([1., 1., 1., -1.])


def ideal_correlations(route):
    xz, zx = {"interleaved": (1, 1), "midrecord": (0, 1)}.get(route, (0, 0))
    return np.array([xz, xz, zx, -zx]) / math.sqrt(2.0)


def cell_table(eff_a, eff_b, correlation):
    # Joint true +/- signs have unbiased single-reader marginals.
    only_a = eff_a * (1.0 - eff_b) / 2.0
    only_b = (1.0 - eff_a) * eff_b / 2.0
    same = eff_a * eff_b * (1.0 + correlation) / 4.0
    opposite = eff_a * eff_b * (1.0 - correlation) / 4.0
    return np.array([[same, opposite, only_a],
                     [opposite, same, only_a],
                     [only_b, only_b, (1.0 - eff_a) * (1.0 - eff_b)]])


def assigned_e(eff_a, eff_b, correlations):
    return eff_a * eff_b * correlations + (1.0 - eff_a) * (1.0 - eff_b)


def clopper_pearson(k, n, tail):
    return [float(beta.ppf(tail, k, n - k + 1)) if k else 0.0,
            float(beta.ppf(1 - tail, k + 1, n - k)) if k < n else 1.0]


def main():
    cal = json.loads(Path("calibration.json").read_text())
    ncal = cal["issued_per_endpoint"]
    hits = np.array([cal["detected_A"], cal["detected_B"]])
    a, b = hits / ncal
    eta_cov = np.diag([a * (1 - a) / ncal, b * (1 - b) / ncal])
    intervals = [clopper_pearson(k, ncal, ALPHA_CAL / 4) for k in hits]
    corners = list(itertools.product(*intervals))
    n_cells = len(ROUTES) * len(SETTINGS) * 9
    # Two-sided binomial cell differences; S sums four +/-1 sample means.
    h_cell = math.sqrt(math.log(2 * n_cells / ALPHA_CELL) / (2 * ISSUED))
    h_s = math.sqrt(8 * math.log(2 * len(ROUTES) / ALPHA_S) / ISSUED)
    result = {
        "id": "LAW-0020", "trial_type": "executed simulation if scored", "issued_per_setting": ISSUED,
        "routes_in_order": list(ROUTES), "settings_in_order": list(SETTINGS),
        "rows_A_columns_B": ["+", "-", "missing"], "one_missing_assignment_local": "+1",
        "efficiencies": [a, b], "calibration_covariance_A_B": eta_cov.tolist(),
        "joint_efficiency_confidence_rectangle": intervals, "allocation_alpha_cell_S_cal": [ALPHA_CELL, ALPHA_S, ALPHA_CAL],
        "cell_count_margin": h_cell, "S_count_margin": h_s,
        "cell_covariance": "blockdiag((diag(p)-p*p^T)/100000) + J cov_eta J^T; p and J in C row-major order",
        "cases": {}, "CHSH": {},
    }
    s_gradients = []
    counting_variances = []
    for route in ROUTES:
        correlations = ideal_correlations(route)
        es = assigned_e(a, b, correlations)
        ideal_s = float(CHSH @ correlations)
        gs = np.array([b * ideal_s - 2 * (1 - b), a * ideal_s - 2 * (1 - a)])
        s_gradients.append(gs)
        counting_variances.append(float(np.sum(1 - es**2) / ISSUED))
        corner_s = [float(CHSH @ assigned_e(ca, cb, correlations)) for ca, cb in corners]
        result["CHSH"][route] = {
            "ideal": ideal_s, "issued": float(CHSH @ es), "issued_Es": es.tolist(),
            "joint_99pct_limits": [min(corner_s) - h_s, max(corner_s) + h_s],
        }
        result["cases"][route] = {}
        for setting, corr in zip(SETTINGS, correlations, strict=True):
            table = cell_table(a, b, corr)
            corners_p = np.array([cell_table(ca, cb, corr) for ca, cb in corners])
            # Exact derivatives, since each probability is affine in each efficiency separately.
            da = cell_table(1., b, corr) - cell_table(0., b, corr)
            db = cell_table(a, 1., corr) - cell_table(a, 0., corr)
            jacobian = np.column_stack([da.ravel(), db.ravel()])
            result["cases"][route][setting] = {
                "p": table.tolist(), "J": jacobian.tolist(),
                "joint_99pct_lower": np.maximum(0, corners_p.min(axis=0) - h_cell).tolist(),
                "joint_99pct_upper": np.minimum(1, corners_p.max(axis=0) + h_cell).tolist(),
            }
    gradients = np.array(s_gradients)
    cov_s = np.diag(counting_variances) + gradients @ eta_cov @ gradients.T
    result["S_covariance_five_routes_delta_approximation"] = cov_s.tolist()
    Path("forecasts.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
