"""Format Agent A's public-input-only forecast for Agent B's evaluator."""
import json
from pathlib import Path

import numpy as np


source = json.loads(Path("forecast.json").read_text())
public_inputs = json.loads(Path("/tmp/probe5-public/inputs/launch-records.json").read_text())
labels = source["ordered_held_ids"]
index = {label: i for i, label in enumerate(labels)}
covariance = np.asarray(source["joint_prediction_error_covariance"])
out = {
    "class": "Agent A independent prospective PROBE-0005 forecast",
    "source_commit": "94b4d8e6",
    "held_stage_outcomes_accessed": False,
    "issued_heldout": 288,
    "forecastable_from_counter": 280,
    "unforecast_missing_counter": 8,
    "families": {},
}
for site, summary in sorted(source["sites"].items()):
    family = site[0]
    site_labels = list(summary["outward_stage"])
    where = [index[label] for label in site_labels]
    local = covariance[np.ix_(where, where)].copy()
    # The original generic predictor propagated a synthetic future stage read.
    # B's evaluator adds that same independent variance.  Remove it here and
    # retain calibration, counter and shared fiducial uncertainty.
    site_input = public_inputs["families"][family][site]
    span = abs(site_input["unit_fiducial_count"] - site_input["home_fiducial_count"])
    stage_variance = (0.36 + 1.0 / 12.0) / span**2
    local[np.diag_indices_from(local)] -= stage_variance
    eigenvalues, vectors = np.linalg.eigh((local + local.T) / 2)
    # Finite Monte Carlo error can leave a small negative eigenvalue after the
    # known independent stage variance is subtracted.  Project that sampling
    # artifact to a documented positive floor before B's Cholesky score.
    positive = eigenvalues[eigenvalues > 0]
    floor = max(1e-12, positive.min() * 1e-6)
    local = (vectors * np.maximum(eigenvalues, floor)) @ vectors.T
    if summary["reject_supplied_c"]:
        c_call = "higher" if summary["c_hat"] > 1.0 else "lower"
    else:
        c_call = "none"
    out["families"].setdefault(family, {})[site] = {
        "labels": site_labels,
        "x": [summary["outward_stage"][label] for label in site_labels],
        "covariance": local.tolist(),
        "c_call": c_call,
        "drive_call": None,
        "fit_diagnostic": {
            "a": summary["a"],
            "c_hat": summary["c_hat"],
            "c_unbounded_above_at_threshold": summary["c_unbounded_above_at_threshold"],
            "q_free": summary["q"],
            "q_newtonian": summary["q_newton"],
            "q_supplied_c": summary["q_supplied_c"],
        },
    }
Path("agent-a-forecast.json").write_text(json.dumps(out, indent=1, allow_nan=False) + "\n")
