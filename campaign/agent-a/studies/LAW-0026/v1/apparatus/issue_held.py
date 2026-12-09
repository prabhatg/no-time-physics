#!/usr/bin/env python3
"""Independent LAW-0026 held instrument.  Do not run before forecast commit."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROUTES = ("A", "B", "C")
WEIGHTS = np.asarray([0.31, 0.42, 0.27])
IDEAL = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
SPIN_X = {"A": -0.087681, "B": -0.162307, "C": -0.126936}
SPIN_X2 = {"A": 0.833670, "B": 0.804080, "C": 0.818809}
EFF, WRONG, SPIN_EFF = 0.970, 0.006, 0.980
N = 100_000


def make_seed(commit: str) -> int:
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("forecast commit must be exactly 40 lowercase hex characters")
    raw = hashlib.sha256(("no-time-physics|LAW-0026|held-v1|" + commit).encode()).digest()
    return int.from_bytes(raw[:16], "big")


def read_pointer(rng, ideal: str) -> str:
    if rng.random() >= EFF:
        return "missing"
    if rng.random() < WRONG:
        return "early" if ideal == "late" else "late"
    return ideal


def entropy(counts: Counter, n: int) -> float:
    return -sum((c / n) * math.log(c / n) for c in counts.values() if c)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--forecast-commit", required=True)
    ap.add_argument("--output", default="held.json")
    args = ap.parse_args()
    rng = np.random.default_rng(make_seed(args.forecast_commit))
    counts = Counter()
    spin_sum = defaultdict(int)
    spin_miss = 0
    route_counts = Counter()
    for _ in range(N):
        route = ROUTES[int(rng.choice(3, p=WEIGHTS))]
        route_counts[route] += 1
        b5 = read_pointer(rng, IDEAL[route][0])
        b6 = read_pointer(rng, IDEAL[route][1])
        cell = f"{b5}_{b6}"
        counts[cell] += 1
        if rng.random() < SPIN_EFF:
            conditional_mean = SPIN_X[route] / SPIN_EFF
            spin_sum[cell] += 1 if rng.random() < (1.0 + conditional_mean) / 2.0 else -1
        else:
            spin_miss += 1

    ideal_heat = entropy(counts, N)
    heat = float(rng.normal(ideal_heat, 0.0025))
    control_n = 30_000
    mix_x2 = float(sum(WEIGHTS[i] * SPIN_X2[r] for i, r in enumerate(ROUTES)))
    controls = {}
    for name, expectation in (("coil_off_x", 0.0), ("coil_off_y", 0.0),
                              ("fundamental_y", 0.0), ("second_harmonic_x", mix_x2),
                              ("second_harmonic_y", 0.0), ("timing_window_swap", 0.0)):
        controls[name] = {"issued": control_n,
                          "signed_sum": int(np.sum(rng.random(control_n) < (1.0 + expectation) / 2.0) * 2 - control_n),
                          "expectation": expectation}
    ruler_n = 40_000
    ruler_missing = int(np.sum(rng.random(ruler_n) < 0.004))
    ruler_read = rng.normal(2.950891, 0.0015, ruler_n - ruler_missing)
    controls["endpoint_ruler"] = {"issued": ruler_n, "missing": ruler_missing,
                                   "mean_m": float(np.mean(ruler_read)),
                                   "sem_m": float(np.std(ruler_read, ddof=1) / math.sqrt(len(ruler_read)))}
    out = {
        "study": "LAW-0026", "status": "held; one issue only",
        "forecast_commit": args.forecast_commit, "primary_issued": N,
        "joint_counts": dict(sorted(counts.items())),
        "spin_signed_sums": dict(sorted(spin_sum.items())), "spin_missing": spin_miss,
        "heat_kBT_per_issue": heat, "heat_sigma": 0.0025,
        "controls": controls,
        "audit": {"route_counts_hidden_diagnostic": dict(route_counts),
                  "total_held_issued": N + 6 * control_n + ruler_n}
    }
    Path(args.output).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()

