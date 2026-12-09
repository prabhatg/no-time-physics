"""Prospective LAW-0026 predictor.  Never imported by the apparatus."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROUTES = ("A", "B", "C")
IDEAL = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
TRITS = ("early", "late", "missing")
CELLS = tuple((a, b) for a in TRITS for b in TRITS)
OMITTED = ("missing", "missing")
SPIN_CELLS = (("early", "early"), ("early", "late"), ("late", "early"), ("late", "late"))
SPIN_X = {"A": -0.087681, "B": -0.162307, "C": -0.126936}
SPIN_X2 = {"A": 0.833670, "B": 0.804080, "C": 0.818809}
POINTER_EFF = 0.970
POINTER_WRONG = 0.006
N_PRIMARY = 100_000
ENSEMBLE_N = 16_384
ENSEMBLE_SEED = 260026
CAL_SIGMA_HEAT = 0.0015
HELD_SIGMA_HEAT = 0.0025


def pointer_probs(ideal: str, eff: float = POINTER_EFF, wrong: float = POINTER_WRONG) -> dict[str, float]:
    other = "early" if ideal == "late" else "late"
    return {ideal: eff * (1.0 - wrong), other: eff * wrong, "missing": 1.0 - eff}


def joint_for_route(route: str, eff: float = POINTER_EFF, wrong: float = POINTER_WRONG) -> dict[tuple[str, str], float]:
    p5 = pointer_probs(IDEAL[route][0], eff, wrong)
    p6 = pointer_probs(IDEAL[route][1], eff, wrong)
    return {(a, b): p5[a] * p6[b] for a, b in CELLS}


def joint(weights: dict[str, float], eff: float = POINTER_EFF, wrong: float = POINTER_WRONG) -> dict[tuple[str, str], float]:
    out = {cell: 0.0 for cell in CELLS}
    for route in ROUTES:
        q = joint_for_route(route, eff, wrong)
        for cell in CELLS:
            out[cell] += weights[route] * q[cell]
    return out


def entropy(probabilities) -> float:
    return -sum(float(p) * math.log(float(p)) for p in probabilities if p > 0.0)


def vector(weights: dict[str, float], eff: float = POINTER_EFF, wrong: float = POINTER_WRONG,
           spin_scale: float = 1.0, heat_scale: float = 1.0,
           last_record_only: bool = False, factorized: bool = False) -> tuple[np.ndarray, dict]:
    q = joint(weights, eff, wrong)
    if factorized:
        p5 = {a: sum(q[(a, b)] for b in TRITS) for a in TRITS}
        p6 = {b: sum(q[(a, b)] for a in TRITS) for b in TRITS}
        used = {(a, b): p5[a] * p6[b] for a, b in CELLS}
    else:
        used = q

    spin = {}
    for cell in SPIN_CELLS:
        if last_record_only:
            b = cell[1]
            denom = sum(q[(a, b)] for a in TRITS)
            numer = 0.0
            for route in ROUTES:
                qr = joint_for_route(route, eff, wrong)
                numer += weights[route] * sum(qr[(a, b)] for a in TRITS) * SPIN_X[route]
            conditional = numer / denom
            spin[cell] = q[cell] * conditional * spin_scale
        else:
            spin[cell] = spin_scale * sum(
                weights[r] * joint_for_route(r, eff, wrong)[cell] * SPIN_X[r] for r in ROUTES
            )

    heat = heat_scale * entropy(used.values())
    labels = [cell for cell in CELLS if cell != OMITTED]
    values = [used[cell] for cell in labels] + [spin[cell] for cell in SPIN_CELLS] + [heat]
    detail = {
        "joint": {f"{a}_{b}": used[(a, b)] for a, b in CELLS},
        "spin_contribution_per_issue": {f"{a}_{b}": spin[(a, b)] for a, b in SPIN_CELLS},
        "heat_kBT_per_issue": heat,
    }
    return np.asarray(values, dtype=float), detail


def infer_weights(cal: dict, eff: float = POINTER_EFF, wrong: float = POINTER_WRONG) -> tuple[dict[str, float], np.ndarray]:
    # Observed late fractions in destructive fifth-only and sixth-only cohorts.
    f5 = cal["fifth_only"]["late"] / cal["fifth_only"]["issued"]
    f6 = cal["sixth_only"]["late"] / cal["sixth_only"]["issued"]
    lo = eff * wrong
    span = eff * (1.0 - 2.0 * wrong)
    wa = (f5 - lo) / span
    wab = (f6 - lo) / span
    wb = wab - wa
    wc = 1.0 - wab
    raw = np.asarray([wa, wb, wc], dtype=float)
    raw = np.clip(raw, 1e-9, None)
    raw /= raw.sum()

    # Delta-method covariance from the two independent binomial fractions.
    n5 = cal["fifth_only"]["issued"]
    n6 = cal["sixth_only"]["issued"]
    v5 = f5 * (1.0 - f5) / n5 / span**2
    v6 = f6 * (1.0 - f6) / n6 / span**2
    cov = np.asarray([[v5, -v5, 0.0], [-v5, v5 + v6, -v6], [0.0, -v6, v6]])
    return dict(zip(ROUTES, raw)), cov


def nuisance_ensemble(cal: dict, *, last_record_only: bool = False,
                      factorized: bool = False) -> tuple[np.ndarray, dict, np.ndarray]:
    weights, wcov = infer_weights(cal)
    rng = np.random.default_rng(ENSEMBLE_SEED)
    # Draw two independent late-fraction latent variables instead of the singular 3-weight covariance.
    w0 = np.asarray([weights[r] for r in ROUTES])
    evals, evecs = np.linalg.eigh(wcov)
    root = evecs @ np.diag(np.sqrt(np.clip(evals, 0.0, None)))
    z = rng.standard_normal((ENSEMBLE_N, 3))
    wd = w0 + z @ root.T
    wd = np.clip(wd, 1e-8, None)
    wd /= wd.sum(axis=1, keepdims=True)
    eff = np.clip(rng.normal(POINTER_EFF, 0.0012, ENSEMBLE_N), 0.90, 0.999)
    wrong = np.clip(rng.normal(POINTER_WRONG, 0.0007, ENSEMBLE_N), 0.0, 0.05)
    spin_scale = rng.normal(1.0, 0.0060, ENSEMBLE_N)
    heat_scale = rng.normal(1.0, CAL_SIGMA_HEAT, ENSEMBLE_N)
    rows = []
    for i in range(ENSEMBLE_N):
        w = dict(zip(ROUTES, wd[i]))
        rows.append(vector(w, eff[i], wrong[i], spin_scale[i], heat_scale[i],
                           last_record_only=last_record_only, factorized=factorized)[0])
    arr = np.asarray(rows)
    return np.cov(arr, rowvar=False, ddof=1), weights, wcov


def canonical_hash(obj) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def load_calibration(path: str | Path = "commissioning.json") -> dict:
    return json.loads(Path(path).read_text())

