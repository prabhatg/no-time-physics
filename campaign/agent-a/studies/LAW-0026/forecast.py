#!/usr/bin/env python3
"""Freeze LAW-0026 candidate and rival forecasts from public commissioning."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from model import (CELLS, ENSEMBLE_N, ENSEMBLE_SEED, OMITTED, ROUTES, SPIN_CELLS,
                   canonical_hash, infer_weights, load_calibration,
                   nuisance_ensemble, vector)


def names() -> list[str]:
    return ([f"p_{a}_{b}" for a, b in CELLS if (a, b) != OMITTED] +
            [f"spin_{a}_{b}" for a, b in SPIN_CELLS] + ["heat_kBT_per_issue"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commissioning", default="commissioning.json")
    ap.add_argument("--output", default="forecast.json")
    args = ap.parse_args()
    raw = Path(args.commissioning).read_bytes()
    cal = json.loads(raw)
    weights, wcov = infer_weights(cal)
    specs = {
        "candidate_linked_records": {},
        "rival_factorized_records": {"factorized": True},
        "rival_last_record_only": {"last_record_only": True},
    }
    models = {}
    for name, flags in specs.items():
        vec, detail = vector(weights, **flags)
        cov, _, _ = nuisance_ensemble(cal, **flags)
        models[name] = {
            "values": vec.tolist(),
            "calibration_covariance": cov.tolist(),
            "calibration_covariance_min_eigenvalue": float(np.linalg.eigvalsh(cov).min()),
            "detail": detail,
        }
    candidate = models["candidate_linked_records"]
    factorized = models["rival_factorized_records"]
    out = {
        "study": "LAW-0026",
        "status": "prospective forecast; no held data inspected",
        "commissioning_sha256": hashlib.sha256(raw).hexdigest(),
        "labels": names(),
        "source_weights": weights,
        "source_weight_covariance": wcov.tolist(),
        "ensemble": {"members": ENSEMBLE_N, "seed": ENSEMBLE_SEED,
                     "method": "fixed Gaussian nuisance ensemble"},
        "primary_issued": 100000,
        "denominator": "all issued; every pointer/spin/ruler miss retained",
        "chi2_cutoff_99_df13": 27.68825,
        "models": models,
        "registered_contrasts": {
            "joint_entropy_candidate_nats": candidate["detail"]["heat_kBT_per_issue"],
            "joint_entropy_factorized_nats": factorized["detail"]["heat_kBT_per_issue"],
            "factorized_minus_linked_heat_kBT_per_issue":
                factorized["detail"]["heat_kBT_per_issue"] - candidate["detail"]["heat_kBT_per_issue"],
        },
        "held_seed_rule": "SHA256(no-time-physics|LAW-0026|held-v1|<immutable forecast commit>)",
        "surviving_rival": "unrestricted hidden path controller",
    }
    out["canonical_content_sha256"] = canonical_hash(out)
    Path(args.output).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

