"""Independent Agent A forecast for PROBE-0007 from public commit 6a19e2a3 only.

The primary length forecast is an optical-ruler ratio.  For every target,
each available colour gives target_transit / unit_transit.  The
medium density, refractive indices, light speed and counter rate cancel because
the unit fiducial and targets share the same path medium at a site.

The optional light-speed calls use an independently coded hyperbolic launch fit
and a three-colour line fit to the unit fiducial.  They are not used in the
length forecasts or their covariance.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


SOURCE_SHA = "6a19e2a3ace34bbc1f9ebc9e87d306fa257cf4d8"
COUNTER_VAR = 2.4166666666666665
STAGE_VAR = 0.4433333333333333


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def gfun(z: np.ndarray) -> np.ndarray:
    z = np.asarray(z, float)
    small = np.abs(z) < 1e-5
    out = np.empty_like(z)
    out[small] = 1 + z[small] / 12 + z[small] ** 2 / 360
    q = np.sqrt(z[~small])
    out[~small] = 2 * (np.cosh(q) - 1) / z[~small]
    return out


def turn(tau: np.ndarray, a: float, beta: float) -> np.ndarray:
    return a * tau**2 / 8 * gfun(beta * a * a * tau**2 / 4)


def turn_slope(tau: np.ndarray, a: float, beta: float) -> np.ndarray:
    h = 1e-5
    return (turn(tau + h, a, beta) - turn(tau - h, a, beta)) / (2 * h)


def mechanical_speed(block: dict, counter_rate: float, reference_count: float) -> tuple[float, float]:
    span = block["unit_fiducial_count"] - block["home_fiducial_count"]
    sign = np.sign(span)
    rows = [r for r in block["launches"].values() if r["counter"] is not None and r["stage_count"] is not None]
    tau = np.array([r["counter"] / counter_rate for r in rows], float)
    x = np.array([sign * (r["stage_count"] - block["home_fiducial_count"]) / abs(span) for r in rows], float)
    sx2 = STAGE_VAR / span**2
    st2 = COUNTER_VAR / counter_rate**2
    late = tau > 0.5 * tau.max()
    a0 = max(8 * np.median(x[late] / tau[late] ** 2), 1e-4)

    def residual(p: np.ndarray) -> np.ndarray:
        a, log_beta, d = p
        beta = math.exp(log_beta)
        variance = sx2 + turn_slope(tau, a, beta) ** 2 * st2
        return np.r_[(x - d - turn(tau, a, beta)) / np.sqrt(variance), d / math.sqrt(sx2)]

    fit = least_squares(residual, np.array([a0, 0.0, 0.0]), bounds=([1e-8, -8, -0.1], [100, 8, 0.1]),
                        xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=5000)
    a, log_beta, _ = fit.x
    beta = math.exp(log_beta)
    c = beta ** -0.5
    cov = np.linalg.inv(fit.jac.T @ fit.jac)
    # log(c) = -log(beta)/2.  Add the common stage/counter transfer scale.
    transfer_rel2 = 2 * STAGE_VAR / span**2 + COUNTER_VAR / reference_count**2
    log_c_var = 0.25 * cov[1, 1] + transfer_rel2
    return c, math.sqrt(max(log_c_var, 0.0))


def optical_speed(block: dict, counter_rate: float) -> tuple[float, float]:
    """Fit half time = intercept + slope * (index - 1).

    A fixed-seed parametric propagation includes counter read noise and the
    published 0.0005 common plus 0.0005 independent relative index errors.
    The returned uncertainty is the standard deviation of log(c_light).
    """
    counts = np.asarray(block["unit_fiducial_transit"], float)
    index = np.asarray(block["calibrated_index"], float)

    def solve(cn: np.ndarray, ix: np.ndarray) -> float:
        h = cn / (2 * counter_rate)
        design = np.column_stack([np.ones(3), ix - 1])
        coef = np.linalg.lstsq(design, h, rcond=None)[0]
        return 1 / coef[0] if coef[0] > 0 else np.nan

    centre = solve(counts, index)
    # Deterministic pseudo-random propagation; seed depends only on public site records.
    material = json.dumps({"counts": counts.tolist(), "index": index.tolist()}, sort_keys=True).encode()
    seed = int.from_bytes(hashlib.sha256(material).digest()[:8], "big")
    rng = np.random.default_rng(seed)
    values = []
    for _ in range(8192):
        cn = counts + rng.normal(0, math.sqrt(COUNTER_VAR), 3)
        common = rng.normal(0, 0.0005)
        independent = rng.normal(0, 0.0005, 3)
        ix = index * (1 + common + independent)
        value = solve(cn, ix)
        if np.isfinite(value) and value > 0:
            values.append(value)
    logs = np.log(values)
    return centre, float(logs.std(ddof=1))


def optical_ruler(block: dict) -> tuple[list[str], np.ndarray, np.ndarray]:
    unit = np.asarray(block["unit_fiducial_transit"], float)
    labels = sorted(label for label, row in block["targets"].items() if any(v is not None for v in row["transit"]))
    n = len(labels)
    means = np.zeros(n)
    target_derivative = np.zeros((n, 3))
    unit_derivative = np.zeros((n, 3))
    for i, label in enumerate(labels):
        raw = block["targets"][label]["transit"]
        used = np.array([value is not None for value in raw])
        target = np.asarray([raw[k] for k in range(3) if used[k]], float)
        fiducial = unit[used]
        ratio = target / fiducial
        variance = COUNTER_VAR / fiducial**2 + COUNTER_VAR * target**2 / fiducial**4
        weight = 1 / variance
        weight /= weight.sum()
        means[i] = weight @ ratio
        target_derivative[i, used] = weight / fiducial
        unit_derivative[i, used] = -weight * target / fiducial**2
    covariance = COUNTER_VAR * target_derivative @ target_derivative.T
    covariance *= np.eye(n)  # target read errors are independent between targets
    covariance += COUNTER_VAR * unit_derivative @ unit_derivative.T
    # The sealed target stage read will be expressed through the public home
    # and unit fiducial counts.  The scorer adds the target-read variance, but
    # not these two transfer reads.  Their errors are shared by all targets at
    # the site and therefore belong in the prospective covariance here.
    stage_span = block["unit_fiducial_count"] - block["home_fiducial_count"]
    stage_scale_var = STAGE_VAR / stage_span**2
    covariance += stage_scale_var * (
        np.outer(1 - means, 1 - means) + np.outer(means, means)
    )
    return labels, means, covariance


def predict(inputs: dict, source_path: Path) -> dict:
    transfer = inputs["counter_transfer"]
    counter_rate = transfer["reference_count"] / transfer["reference_interval"]
    out = {
        "lane": "PROBE-0007",
        "peer": "Agent A",
        "kind": "prospective target-stage forecasts from public calibration inputs only",
        "source_commit": SOURCE_SHA,
        "source_file_sha256": digest(source_path),
        "method": "available-colour target/unit optical-ruler ratios with shared unit-transit and stage-transfer covariance",
        "issued_targets": 0,
        "forecast_targets": 0,
        "targets_with_one_missing_transit": [],
        "unforecast_no_usable_transits": [],
        "families": {},
    }
    for family, sites in inputs["families"].items():
        out["families"][family] = {}
        for site, block in sites.items():
            labels, mean, covariance = optical_ruler(block)
            missing_one = sorted(
                label for label, row in block["targets"].items()
                if sum(value is None for value in row["transit"]) == 1
            )
            unforecast = sorted(set(block["targets"]) - set(labels))
            c_m, se_log_m = mechanical_speed(block, counter_rate, transfer["reference_count"])
            c_l, se_log_l = optical_speed(block, counter_rate)
            log_ratio = math.log(c_l / c_m)
            ratio_se = math.sqrt(se_log_m**2 + se_log_l**2)
            z = log_ratio / ratio_se if ratio_se > 0 else 0.0
            resolved = ratio_se <= 0.005
            call = "slower" if resolved and z < -3.5 else "faster" if resolved and z > 3.5 else "none"
            out["families"][family][site] = {
                "labels": labels,
                "x": mean.tolist(),
                "covariance": covariance.tolist(),
                "light_call": call,
                "diagnostic": {
                    "c_mechanical": c_m,
                    "c_light": c_l,
                    "light_over_mechanical": c_l / c_m,
                    "log_ratio_se": ratio_se,
                    "z": z,
                    "resolved": resolved,
                    "targets_with_one_missing_transit": missing_one,
                    "unforecast_no_usable_transits": unforecast,
                },
            }
            out["issued_targets"] += len(block["targets"])
            out["forecast_targets"] += len(labels)
            out["targets_with_one_missing_transit"].extend(missing_one)
            out["unforecast_no_usable_transits"].extend(unforecast)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    inputs = json.loads(args.inputs.read_text())
    result = predict(inputs, args.inputs)
    args.output.write_text(json.dumps(result, indent=1, allow_nan=False) + "\n")
    calls = {site: e["light_call"] for fam in result["families"].values() for site, e in fam.items()}
    print(json.dumps({"issued": result["issued_targets"], "forecast": result["forecast_targets"],
                      "one_missing_transit": len(result["targets_with_one_missing_transit"]),
                      "unforecast": len(result["unforecast_no_usable_transits"]), "calls": calls}, indent=1))


if __name__ == "__main__":
    main()
