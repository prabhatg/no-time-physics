#!/usr/bin/env python3
"""Independent post-reveal evaluator for Agent A's frozen PROBE-0007 forecast.

This implementation was not derived from Agent B's score.py.  It evaluates the
target-stage forecast directly from the public stage calibration and revealed
counts, adds one future target-stage read variance, and applies a 99% chi-square
region to each requested subset.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import chi2


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def region(residuals: list[np.ndarray], covariances: list[np.ndarray]) -> dict:
    if not residuals:
        return {"n": 0, "Q": 0.0, "limit_99": 0.0, "inside": True}
    d = np.concatenate(residuals)
    n = len(d)
    cov = np.zeros((n, n))
    offset = 0
    for block in covariances:
        m = len(block)
        cov[offset:offset + m, offset:offset + m] = block
        offset += m
    q = float(d @ np.linalg.solve(cov, d))
    return {
        "n": n, "Q": q, "limit_99": float(chi2.ppf(0.99, n)), "inside": bool(q <= chi2.ppf(0.99, n)),
        "max_abs_residual": float(np.abs(d).max()), "rms_residual": float(np.sqrt(np.mean(d**2))),
        "covariance_min_eigenvalue": float(np.linalg.eigvalsh(cov).min()),
    }


def score_subset(family: str, inputs: dict, sealed: dict, forecast: dict, predicate) -> dict:
    residuals, covariances = [], []
    for site, entry in forecast["families"][family].items():
        if not predicate(site):
            continue
        public = inputs["families"][family][site]
        secret = sealed["families"][family][site]
        span = public["unit_fiducial_count"] - public["home_fiducial_count"]
        observed = {}
        for label, target in secret["targets"].items():
            if target["stage_count"] is not None:
                observed[label] = float(np.sign(span) *
                    (target["stage_count"] - public["home_fiducial_count"]) / abs(span))
        indices = [i for i, label in enumerate(entry["labels"]) if label in observed]
        if not indices:
            continue
        pred = np.asarray(entry["x"], dtype=float)[indices]
        obs = np.asarray([observed[entry["labels"][i]] for i in indices])
        fcov = np.asarray(entry["covariance"], dtype=float)[np.ix_(indices, indices)]
        target_read_variance = inputs["stage_read_variance_counts2"] / (span * span)
        residuals.append(obs - pred)
        covariances.append(fcov + target_read_variance * np.eye(len(indices)))
    return region(residuals, covariances)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--design", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, required=True)
    ap.add_argument("--sealed", type=Path, required=True)
    ap.add_argument("--forecast", type=Path, required=True)
    ap.add_argument("--published-peer-score", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=Path("independent-score.json"))
    args = ap.parse_args()
    design = json.loads(args.design.read_text())
    inputs = json.loads(args.inputs.read_text())
    sealed = json.loads(args.sealed.read_text())
    forecast = json.loads(args.forecast.read_text())
    published = json.loads(args.published_peer_score.read_text())["peers"]["agent-a-forecast.json"]
    # Put the future target-read variance beside the public records used here.
    inputs["stage_read_variance_counts2"] = design["stage"]["per_read_variance_counts2"]
    results = {}
    reproduction_errors = []
    for family in design["families"]:
        truth = sealed["families"][family]
        one = lambda site, t=truth: t[site]["light_ratio"] == 1.0
        two = lambda site, t=truth: t[site]["light_ratio"] != 1.0
        results[family] = {
            "all": score_subset(family, inputs, sealed, forecast, lambda _: True),
            "one_speed_sites": score_subset(family, inputs, sealed, forecast, one),
            "two_speed_sites": score_subset(family, inputs, sealed, forecast, two),
        }
        for section in ("all", "one_speed_sites", "two_speed_sites"):
            reproduction_errors.append(abs(results[family][section]["Q"] - published[family][section]["chi2"]))
    calls = {site: entry["light_call"] for family in forecast["families"].values() for site, entry in family.items()}
    truth_calls = {}
    for family in design["families"]:
        for site, entry in sealed["families"][family].items():
            ratio = entry["light_ratio"]
            truth_calls[site] = "none" if ratio == 1.0 else ("slower" if ratio < 1.0 else "faster")
    out = {
        "lane": "PROBE-0007", "agent": "A", "kind": "independent post-reveal score",
        "source_result_commit": "cfe694a9", "forecast_sha256": file_hash(args.forecast),
        "sealed_sha256": file_hash(args.sealed), "results": results,
        "calls": calls, "truth_calls": truth_calls,
        "false_calls": [s for s in calls if calls[s] != "none" and calls[s] != truth_calls[s]],
        "missed_nonunit_sites": [s for s in calls if calls[s] == "none" and truth_calls[s] != "none"],
        "maximum_abs_Q_difference_from_published_score": max(reproduction_errors),
        "all_regions_inside": all(v[section]["inside"] for v in results.values()
                              for section in ("all", "one_speed_sites", "two_speed_sites")),
        "pass": max(reproduction_errors) < 1e-9 and not [s for s in calls if calls[s] != "none" and calls[s] != truth_calls[s]],
        "interpretation": "Target/unit transit ratios predict length but cancel speed; calls use the separate mechanical/optical speed fit."
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(out, indent=2, sort_keys=True))
    if not out["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

