"""LAW-0040. Independent magnetic-basis trace check on small carriers.

Run beside raw.csv and calibration.csv. No coupling coefficients, dimension
recurrences, or forecast formulas enter the calculation. All operators are
real in this basis. The largest density matrix is 288 by 288.
"""
import csv
from fractions import Fraction
from math import prod
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


HERE = Path(__file__).resolve().parent
DESIGNS = ("ideal", "bare", "wide", "half", "swap", "undo")
ATOL = 1e-11


def casimir(dims, sites):
    """J² on the named sites using J- J+ + Jz (Jz + I), in units of hbar²."""
    d = prod(dims)
    z = np.zeros((d, d))
    up = np.zeros_like(z)
    for i in sites:
        dim = dims[i]
        j = (dim - 1) / 2
        m = np.arange(dim) - j
        ladder = np.sqrt((j - m[:-1]) * (j + m[:-1] + 1))
        left, right = np.eye(prod(dims[:i])), np.eye(prod(dims[i + 1:]))
        z += np.kron(left, np.kron(np.diag(m), right))
        up += np.kron(left, np.kron(np.diag(ladder, -1), right))
    return up.T @ up + z @ z + z


def projector(eigenpairs, target):
    values, vectors = eigenpairs
    basis = vectors[:, np.abs(values - target) < 1e-9]
    # An absent angular-momentum sector is a zero projector.
    return basis @ basis.T


def top(dims):
    eig = np.linalg.eigh(casimir(dims, range(len(dims))))
    return projector(eig, eig[0][-1])


def storage(rho, dims, design):
    """The final two tensor factors are the last B spin and the spectator."""
    if design not in ("half", "swap", "undo"):
        return rho
    perm = np.arange(prod(dims)).reshape(dims).swapaxes(-1, -2).ravel()
    exchanged = rho[np.ix_(perm, perm)]
    if design == "undo":
        return exchanged[np.ix_(perm, perm)]
    if design == "half":
        return (rho + exchanged) / 2
    return exchanged


def coincidence(n, k):
    a, b, spectator = (3,) * n, (2,) * k, (2,)
    dims = a + b + spectator
    d = prod(dims)
    # The input is I/d. P(I/d)P is kept subnormalized to count misses.
    p = np.kron(np.kron(top(a), top(b)), np.eye(2))
    prepared = p @ p / d
    ab = np.linalg.eigh(casimir(a + b, range(n + k)))
    zero = np.kron(projector(ab, 0), np.eye(2))
    triplet = np.kron(projector(ab, 2), np.eye(2))
    for design in DESIGNS:
        rho = np.eye(d) / d if design == "bare" else prepared
        final = storage(rho, dims, design)
        gate = zero + triplet if design == "wide" else zero
        yield (design, n, k), (np.trace(rho), np.trace(gate @ final))


def calibration():
    # Separate B-only cohort. Condition on successful maximum-spin sorting.
    dims = (2, 2, 2)
    p = np.kron(top(dims[:2]), np.eye(2))
    rho = p / np.trace(p)
    first_and_spectator = projector(np.linalg.eigh(casimir(dims, (0, 2))), 0)
    for design in DESIGNS:
        yield design, np.trace(first_and_spectator @ storage(rho, dims, design))


def rows(name):
    with (HERE / name).open(newline="", encoding="utf-8") as stream:
        yield from csv.DictReader(stream)


def check(key, actual, value):
    reference = float(Fraction(value))
    if not np.isfinite(actual) or abs(actual - reference) > ATOL:
        raise AssertionError((key, actual, value))


def main():
    pending = dict(pair for n in range(1, 3) for k in range(1, 5)
                   for pair in coincidence(n, k))
    count = len(pending)
    for row in rows("raw.csv"):
        key = row["design"], int(row["n"]), int(row["k"])
        if key[1] in (1, 2) and 1 <= key[2] <= 4 and key[0] in DESIGNS:
            arrival, hit = pending.pop(key)
            check((key, "arrived"), arrival, row["arrived"])
            check((key, "hit"), hit, row["hit"])
    if pending:
        raise AssertionError(("Missing raw rows", sorted(pending)))
    remaining = dict(calibration())
    for row in rows("calibration.csv"):
        key = row["design"]
        if key in DESIGNS:
            check((key, "pair_singlet"), remaining.pop(key), row["pair_singlet"])
    if remaining:
        raise AssertionError(("Missing calibration rows", sorted(remaining)))
    print(f"Direct spin matrices agree on {count} arrival and hit pairs "
          f"and {len(DESIGNS)} calibration traces at absolute tolerance {ATOL:g}.")


if __name__ == "__main__":
    main()
