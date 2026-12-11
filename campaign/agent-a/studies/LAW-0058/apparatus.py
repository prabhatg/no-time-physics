"""Hidden metric/source generator for the staged simulation."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from predict import write


def geometry(scales, epsilon=0.0):
    """Normalized diamond volumes and centerline proper intervals."""
    nodes, weights = np.polynomial.legendre.leggauss(4)
    volume = 0.0
    for t_center in (-0.5, 0.5):
        for t_node, t_weight in zip(nodes, weights):
            t = t_center + t_node / 2
            radius = 1 - abs(t)
            for x_node, x_weight in zip(nodes, weights):
                x = radius * x_node
                volume += t_weight * x_weight * radius * (1 + epsilon * (1 - 6 * x**2)) / 4
    assert abs(volume - 1) < 2e-14
    numeric = np.asarray(scales, dtype=float)
    return volume * numeric**2, numeric * math.sqrt(1 + epsilon)


def generate(design, seed):
    rng, count_rng, phase_rng, decay_rng, order_rng = (
        np.random.default_rng(s) for s in np.random.SeedSequence(int(seed, 16)).spawn(5)
    )
    issued = design["decay_trials"]
    q0 = design["poisson_reference_mean"]

    def reads(intervals, signs, drift):
        a_rate = design["nominal_cycles"]
        b_rate = design["nominal_hazard"]
        a_sensitivity = design["a_sign_response"]
        b_sensitivity = design["b_sign_response"]
        cycles = drift * a_rate * np.dot(intervals, 1 + a_sensitivity * np.asarray(signs))
        optical_depth = drift * b_rate * np.dot(intervals, 1 + b_sensitivity * np.asarray(signs))
        noisy_phase = phase_rng.normal(cycles, design["phase_noise_cycles"])
        survived = decay_rng.binomial(issued, math.exp(-optical_depth))
        return {
            "cycles": float(noisy_phase), "survived": int(survived), "trials": issued,
            "expected_cycles": float(cycles), "expected_hazard": float(optical_depth),
        }

    calibration = []
    for _ in range(design["calibration_pairs"]):
        for sign in (-1, 1):
            observed = reads([1.0], [sign], 1.0)
            calibration.append({
                "sign": sign, "events": int(count_rng.poisson(q0)),
                **{key: observed[key] for key in ("cycles", "survived", "trials")},
            })
    public_routes, truth = [], {}

    def append(world, scales, signs, *, epsilon=0.0, density=1.0, drift=1.0, counts=None):
        volume, proper = geometry(scales, epsilon)
        means = q0 * density * volume
        if counts is None:
            counts = count_rng.poisson(means)
        key = rng.bytes(10).hex()
        public_routes.append({"id": key, "counts": [int(n) for n in counts], "sign": list(signs), "trials": issued})
        truth[key] = {
            "world": world, "metric_scales": [float(a) for a in scales], "epsilon": epsilon,
            "cell_intervals": proper.tolist(), "route_interval_units": float(proper.sum()),
            "relative_density": density, "mean_counts": means.tolist(), "clock_drift": drift,
            **reads(proper, signs, drift),
        }

    primary_a = rng.uniform(0.98, 1.04, 4)
    primary_b = primary_a * rng.uniform(1.16, 1.31, 4)
    signs = (-1, 1, 1, -1)
    for side, scales in (("A", primary_a), ("B", primary_b)):
        for orientation in (1, -1):
            append(f"primary-{side}", scales, [orientation * s for s in signs])

    varied = rng.uniform([0.52, 0.68, 1.3, 1.54], [0.61, 0.81, 1.4, 1.66])
    flat = np.repeat(math.sqrt(float(np.mean(varied**2))), 4)
    total = count_rng.poisson(q0 * sum(varied**2))
    for label, scales in (("varied", varied), ("flat", flat)):
        weights = scales**2 / sum(scales**2)
        append(f"pool-{label}", scales, signs, counts=count_rng.multinomial(total, weights))

    for challenge in ("density", "shape", "shared-clock"):
        scales = rng.uniform(0.89, 1.17, 4)
        volume, _ = geometry(scales)
        same_counts = count_rng.poisson(q0 * volume)
        append(challenge + "-reference", scales, signs, counts=same_counts)
        factor = float(rng.uniform(1.10, 1.19))
        if challenge == "density":
            append(challenge + "-changed", scales * factor, signs, density=1 / factor**2, counts=same_counts)
        elif challenge == "shape":
            epsilon = float(rng.uniform(0.115, 0.165))
            append(challenge + "-changed", scales, signs, epsilon=epsilon, counts=same_counts)
        else:
            append(challenge + "-changed", scales, signs, drift=factor, counts=same_counts)

    order_rng.shuffle(public_routes)
    return {"calibration": calibration, "routes": public_routes}, truth


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("design", type=Path)
    parser.add_argument("seed", type=Path)
    parser.add_argument("public", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("commitment", type=Path)
    args = parser.parse_args()
    seed = args.seed.read_text().strip()
    assert len(seed) == 64
    public, truth = generate(json.loads(args.design.read_text()), seed)
    write(args.public, public)
    write(args.vault, truth)
    write(args.commitment, {
        label: hashlib.sha256(path.read_bytes()).hexdigest()
        for label, path in (("data", args.public), ("seed", args.seed), ("truth", args.vault))
    })


if __name__ == "__main__":
    main()
