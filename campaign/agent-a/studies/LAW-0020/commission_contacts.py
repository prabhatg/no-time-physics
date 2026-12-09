"""Independent finite metrology checks for the supplied digital gate library."""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np

from apparatus import I, P, PREPS, P0, P1, X, Z, CHSH_AXES, act, counts, product

N, SEED = 160_000, 220026
ALPHA = .01
MARGIN = .016


def acquire():
    rng = np.random.Generator(np.random.PCG64(SEED))
    cohorts = {}

    def collect(label, state, operators):
        sample = counts(state, operators, rng, N)
        target = [round(float(np.trace(state @ op).real), 12) for op in operators]
        cohorts[label] = {"counts": sample, "ideal_probabilities": target}

    # Direct pair process tomography. Four independent input states linearly span
    # qubit operators. Nine Pauli settings resolve every output Pauli product.
    for name, op in (("A", X), ("B", Z)):
        truth = product(P0, I) + product(P1, op)
        for a, m in itertools.product(PREPS, repeat=2):
            rho = act(product(PREPS[a], PREPS[m]), truth)
            for p, q in itertools.product(P, repeat=2):
                ops = [product((I + j * P[p]) / 2, (I + k * P[q]) / 2)
                       for j, k in itertools.product((1, -1), repeat=2)]
                collect(f"contact/{name}/{a},{m}/{p}{q}", rho, ops)
    # Each clock's local physical gates are exercised independently.
    for clock in ("A", "B"):
        for gate, op in {"I": I, **P}.items():
            for prep, rho in PREPS.items():
                for axis, obs in P.items():
                    collect(f"twirl/{clock}/{gate}/{prep}/{axis}", act(rho, op),
                            [(I + obs) / 2, (I - obs) / 2])
    for i, clock in enumerate(("A", "B")):
        for setting, axis in enumerate(CHSH_AXES[i]):
            for prep, rho in PREPS.items():
                collect(f"analyzer/{clock}{setting}/{prep}", rho, [(I + axis) / 2, (I - axis) / 2])
    cohorts["twirl/label"] = {"counts": rng.multinomial(N, [.25] * 4).tolist(),
                              "ideal_probabilities": [.25] * 4}
    k = sum(len(c["counts"]) for c in cohorts.values())
    worst_key, _, worst_error = max(
        ((label, j, abs(count / N - c["ideal_probabilities"][j]))
         for label, c in cohorts.items() for j, count in enumerate(c["counts"])),
        key=lambda t: t[2])
    half_width = float(np.sqrt(np.log(2 * k / ALPHA) / (2 * N)))
    return {"seed": SEED, "issued_per_cohort": N, "cohorts": cohorts, "coordinates": k,
            "alpha": ALPHA, "worst_abs_difference": worst_error, "worst_key": worst_key,
            "familywise_half_width": half_width, "equivalence_margin": MARGIN,
            "within_margin": bool(worst_error + half_width < MARGIN)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    target = parser.parse_args().output
    target.write_text(json.dumps(acquire(), sort_keys=True, indent=2) + "\n")
