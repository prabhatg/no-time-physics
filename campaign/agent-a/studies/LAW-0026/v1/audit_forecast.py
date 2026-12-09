#!/usr/bin/env python3
"""Equation-level audit implemented without importing the predictor model."""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

TRITS = ("early", "late", "missing")
ROUTES = ("A", "B", "C")
IDEAL = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
X = {"A": -0.087681, "B": -0.162307, "C": -0.126936}


def response(ideal, eff, wrong):
    other = "late" if ideal == "early" else "early"
    return {ideal: eff * (1 - wrong), other: eff * wrong, "missing": 1 - eff}


def main() -> None:
    cal = json.loads(Path("commissioning.json").read_text())
    fc = json.loads(Path("forecast.json").read_text())
    eff, wrong = 0.970, 0.006
    lo, span = eff * wrong, eff * (1 - 2 * wrong)
    f5 = cal["fifth_only"]["late"] / cal["fifth_only"]["issued"]
    f6 = cal["sixth_only"]["late"] / cal["sixth_only"]["issued"]
    w = {"A": (f5 - lo) / span, "B": (f6 - f5) / span, "C": 1 - (f6 - lo) / span}
    s = sum(w.values())
    w = {k: max(1e-9, v) / s for k, v in w.items()}
    joint = {(a, b): 0.0 for a in TRITS for b in TRITS}
    spin = {(a, b): 0.0 for a in ("early", "late") for b in ("early", "late")}
    for r in ROUTES:
        p5 = response(IDEAL[r][0], eff, wrong)
        p6 = response(IDEAL[r][1], eff, wrong)
        for cell in joint:
            q = p5[cell[0]] * p6[cell[1]]
            joint[cell] += w[r] * q
            if cell in spin:
                spin[cell] += w[r] * q * X[r]
    entropy = -sum(p * math.log(p) for p in joint.values() if p)
    cand = fc["models"]["candidate_linked_records"]
    got_joint = cand["detail"]["joint"]
    got_spin = cand["detail"]["spin_contribution_per_issue"]
    errors = []
    for (a, b), value in joint.items():
        errors.append(abs(value - got_joint[f"{a}_{b}"]))
    for (a, b), value in spin.items():
        errors.append(abs(value - got_spin[f"{a}_{b}"]))
    errors.append(abs(entropy - cand["detail"]["heat_kBT_per_issue"]))
    eigen = {name: float(np.linalg.eigvalsh(np.asarray(m["calibration_covariance"])).min())
             for name, m in fc["models"].items()}
    out = {"study": "LAW-0026", "independent_implementation": True,
           "max_abs_equation_difference": max(errors), "joint_sum": sum(joint.values()),
           "source_weight_sum": sum(w.values()), "covariance_min_eigenvalues": eigen,
           "pass": max(errors) < 1e-12 and abs(sum(joint.values()) - 1) < 1e-12 and all(v > -1e-15 for v in eigen.values())}
    Path("forecast-audit.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    if not out["pass"]:
        raise SystemExit("forecast audit failed")


if __name__ == "__main__":
    main()

