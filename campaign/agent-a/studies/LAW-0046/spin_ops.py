"""Casimir operators from the LAW-0040 magnetic-basis audit."""
import os
from math import prod
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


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
