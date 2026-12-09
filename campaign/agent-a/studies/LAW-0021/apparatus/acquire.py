"""LAW-0021 synthetic spin acquisition. Uses no position survey or forecast files."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


CASES = {"idle": (0.0, 0.0), "linear+": (0.6, 0.0), "linear-": (-0.6, 0.0),
         "curve+": (0.0, 4.0), "curve-": (0.0, -4.0)}
# Analyzer zero, accepted fraction, visibility and shim phase response relative to neutron.
READERS = {"N_mid": (0.08, 0.970, 0.92, 1.0),
           "N_mix": (0.08, 0.970, 0.92, 1.0),
           "Hg": (-0.03, 0.985, 0.95, 0.26)}
N_PER_READING = 500_000
HEIGHT_M = 0.12
RADIUS_M = 0.06
GATE_S = 40.0
GAMMA_N_RAD_S_T = 1.832e8
FIELD_T = 50e-6


def quadrature_shell(linear, curvature, shell, order):
    """Integrate the longitudinal precession frequency on a trapped energy shell.

    xyz are measured in trap-height units. At fixed total kinetic+gravitational
    energy the 3-D momentum-shell volume per unit height is proportional to the
    available momentum magnitude. Let x be that magnitude in floor units.
    Then z=h*(1-x*x) and the normalized phase-space weight is 3*x*x dx.
    Hg uses a uniform vertical measure. Independent radial variable u=r²/R² is
    uniform for both geometries. The supplied ergodic, secular approximation
    averages frequency before spinning each shell, without artificial inter-shell mixing.
    """
    nodes, weights = np.polynomial.legendre.leggauss(order)
    unit = (1.0 + nodes) / 2.0
    weights = weights / 2.0
    r = RADIUS_M / HEIGHT_M * np.sqrt(unit)[None, :]
    if shell is None:
        z = unit[:, None]
        vertical_weight = weights
    else:
        z = shell * (1 - unit[:, None]**2)
        vertical_weight = 3 * unit**2 * weights
    require(np.isclose(vertical_weight.sum(), 1.0), "vertical normalization")
    phase_scale = GATE_S * GAMMA_N_RAD_S_T
    # Axisymmetric vacuum shims. Bz has linear and harmonic quadratic terms.
    delta_z = (linear*z + curvature*(z*z - r*r/2)) / phase_scale
    radial = (-linear*r/2 - curvature*z*r) / phase_scale
    longitudinal = FIELD_T + delta_z
    # Stable |B|-B0 even where the longitudinal and radial responses are tiny.
    increment = delta_z + radial**2 / (np.hypot(longitudinal, radial) + longitudinal)
    return float(phase_scale * vertical_weight @ increment @ weights)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def pack_cells(cells):
    """Four electrical cells per byte, in issue order, low two bits first."""
    matrix = cells.reshape(-1, 4)
    return matrix[:, 0] | (matrix[:, 1] << 2) | (matrix[:, 2] << 4) | (matrix[:, 3] << 6)


def acquire(seed):
    rng = np.random.Generator(np.random.PCG64(int.from_bytes(seed, "big")))
    result, ledger = {}, {}
    for name, (linear, curvature) in CASES.items():
        result[name] = {}
        for sample, (zero, efficiency, visibility, ratio) in READERS.items():
            shell_heights = {"N_mid": (0.5,), "N_mix": (0.25, 0.75), "Hg": (None,)}[sample]
            phase = []
            for shell in shell_heights:
                coarse = quadrature_shell(linear, curvature, shell, 20)
                full = quadrature_shell(linear, curvature, shell, 40)
                require(abs(full - coarse) < 1e-9, "spatial quadrature convergence")
                phase.append(zero + ratio*full)
            result[name][sample] = {}
            for analyzer, project in (("X", np.cos), ("Y", np.sin)):
                plus_prob = (1 + visibility * project(phase)) / 2
                if len(phase) == 2:
                    assigned = (rng.random(N_PER_READING) >= 0.5).astype(np.uint8)
                    probability = plus_prob[assigned]
                else:
                    probability = plus_prob[0]
                # Each issued spin has its own projection and reader acceptance.
                observed = (rng.random(N_PER_READING) >= probability).astype(np.uint8)
                observed[rng.random(N_PER_READING) >= efficiency] = 2
                cells = np.bincount(observed, minlength=3)
                result[name][sample][analyzer] = cells.tolist()
                ledger[f"{name}_{sample}_{analyzer}"] = pack_cells(observed)
    return result, ledger


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", required=True, type=Path, help="32-character hexadecimal seed file")
    parser.add_argument("--output", required=True, type=Path, help="new or empty output directory")
    args = parser.parse_args()
    seed = bytes.fromhex(args.seed.read_text().strip())
    require(len(seed) == 16, "seed must contain exactly 16 bytes")
    manifest = json.loads(Path(__file__).with_name("apparatus-freeze.json").read_text())
    require(hashlib.sha256(seed).hexdigest() == manifest["sha256_of_seed_bytes"], "seed commitment mismatch")
    args.output.mkdir(exist_ok=True, parents=True)
    result, ledger = acquire(seed)
    with (args.output / "held.json").open("x") as dest:
        json.dump(result, dest, indent=2)
        dest.write("\n")
    with (args.output / "issued.npz").open("xb") as dest:
        np.savez_compressed(dest, **ledger)


if __name__ == "__main__":
    main()
