"""Convert Agent B's public PROBE-0005 records to Agent A's fit packet.

Reads calibration stage and counter records plus held counter records only.  The
sealed held stage file is neither an input nor named here.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

from predict import stage


STAGE_READ_VARIANCE_COUNTS2 = 0.36 + 1.0 / 12.0
COUNTER_READ_VARIANCE_CYCLES2 = 1.5**2 + 2.0 / 12.0
COUNTER_RATE_RELATIVE_SE = 1.53e-4


def preliminary_forecast(t, x, held_t):
    t_ref = max(t)
    u = np.asarray(t) / t_ref
    start = [max(float(np.median(np.asarray(x) / np.maximum(u * u, 1e-12))), 1e-8), 0.1, 0.0]

    def residual(z):
        return np.asarray(x) - stage(u, z[0], z[1], z[2])

    fit = least_squares(
        residual,
        start,
        bounds=([0.0, 0.0, -np.inf], [np.inf, np.inf, np.inf]),
        x_scale="jac",
        max_nfev=2000,
    )
    if not fit.success:
        raise RuntimeError(f"preliminary fit failed: {fit.message}")
    return stage(np.asarray(held_t) / t_ref, *fit.x)


def adapt(source):
    rate = source["counter_transfer"]["reference_count"] / source["counter_transfer"]["reference_interval"]
    rows = []
    site_meta = {}
    for family, sites in source["families"].items():
        for site, block in sites.items():
            home = block["home_fiducial_count"]
            unit = block["unit_fiducial_count"]
            signed_span = unit - home
            sign = float(np.sign(signed_span))
            span = abs(signed_span)
            prelim_t, prelim_x = [], []
            for label, value in block["calibration"].items():
                t = None if value["counter"] is None else value["counter"] / rate
                x = None if value["stage_count"] is None else sign * (value["stage_count"] - home) / span
                rows.append({"id": label, "site": site, "family": family, "role": "cal", "t": t, "x": x})
                if t is not None and x is not None:
                    prelim_t.append(t)
                    prelim_x.append(x)
            held_with_counter = []
            for label, value in block["heldout"].items():
                t = None if value["counter"] is None else value["counter"] / rate
                rows.append({"id": label, "site": site, "family": family, "role": "hold", "t": t, "x": None})
                if t is not None:
                    held_with_counter.append((label, t))
            predicted = preliminary_forecast(prelim_t, prelim_x, [v for _, v in held_with_counter])
            site_meta[site] = {
                "home": home,
                "unit": unit,
                "sign": sign,
                "span": span,
                "held_prediction": dict(zip([k for k, _ in held_with_counter], predicted.tolist())),
            }

    coordinates = []
    by_id = {row["id"]: row for row in rows}
    for row in rows:
        if row["t"] is not None:
            coordinates.append([row["id"], "t"])
        if row["role"] == "cal" and row["x"] is not None:
            coordinates.append([row["id"], "x"])
        if row["role"] == "hold" and row["t"] is not None:
            coordinates.append([row["id"], "x"])
    index = {tuple(axis): i for i, axis in enumerate(coordinates)}
    cov = np.zeros((len(coordinates), len(coordinates)))

    time_axes = [(i, by_id[label]["t"]) for i, (label, kind) in enumerate(coordinates) if kind == "t"]
    for i, _ in time_axes:
        cov[i, i] += COUNTER_READ_VARIANCE_CYCLES2 / rate**2
    time_sensitivity = np.zeros(len(coordinates))
    for i, value in time_axes:
        time_sensitivity[i] = -value * COUNTER_RATE_RELATIVE_SE
    cov += np.outer(time_sensitivity, time_sensitivity)

    for site, meta in site_meta.items():
        x_axes = []
        for label, kind in coordinates:
            if kind != "x" or by_id[label]["site"] != site:
                continue
            row = by_id[label]
            center = row["x"] if row["role"] == "cal" else meta["held_prediction"][label]
            x_axes.append((index[label, "x"], center))
        launch = np.zeros(len(coordinates))
        d_home = np.zeros(len(coordinates))
        d_unit = np.zeros(len(coordinates))
        for i, center in x_axes:
            label = coordinates[i][0]
            # B's evaluator adds one future stage-read variance to every
            # revealed peer residual.  Include shot noise here for calibration
            # reads only, avoiding a double count on held stage observations.
            if by_id[label]["role"] == "cal":
                launch[i] = meta["sign"] / meta["span"]
            d_home[i] = meta["sign"] * (center - 1.0) / meta["span"]
            d_unit[i] = -meta["sign"] * center / meta["span"]
        cov += STAGE_READ_VARIANCE_COUNTS2 * (
            np.diag(launch * launch) + np.outer(d_home, d_home) + np.outer(d_unit, d_unit)
        )

    return {
        "schema": "agent-a-probe-5-public-v1",
        "source_commit": "94b4d8e6",
        "source_sha256": "30ad5408653d741d37dbc5d001684b43c6b1e4757e7b04492c38493ba0d863ad",
        "units": {"t": "T571 phase-standard time unit", "x": "per-site fiducial length unit", "c": "site length per time"},
        "supplied_c": 1.0,
        "issued": {"calibration": 252, "heldout": 288},
        "rows": rows,
        "coordinates": coordinates,
        "covariance": cov.tolist(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    packet = adapt(json.loads(args.source.read_text()))
    args.output.write_text(json.dumps(packet, indent=1, allow_nan=False) + "\n")
