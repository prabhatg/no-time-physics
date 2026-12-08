"""T16 finite-chain generator and bright-subspace decomposition, reused for T17."""
from itertools import chain
import numpy as np
from scipy.linalg import eigvals, schur
from scipy.linalg.lapack import dtrsyl

N = 120
KAPPA = 0.5
START = 8
FAR = 10
PHASE_BIT = np.array([(site in (2, 4, 5, 7) or (site >= 8 and site % 2 == 0))
                      ^ (state != 0) for site in range(40) for state in range(3)])
PHASE = np.where(PHASE_BIT, 1j, 1.)
EXCHANGE = {"A": (1, 2/3), "B": (2, 1.)}


def gauge_term(matrix, u, v, energy):
    if PHASE_BIT[u] == PHASE_BIT[v]:
        raise ValueError("Hamiltonian edge does not flip the bipartite color.")
    matrix[u, v] += (-1 if PHASE_BIT[u] else 1) * energy
    matrix[v, u] = -matrix[u, v]


class Receiver:
    def __init__(self, upper, lower, connected=True):
        self.base = np.zeros((N, N))
        self.bonds = np.zeros((3, N, N))
        for site, char in enumerate(upper + lower, 2):
            if char in EXCHANGE:
                state, g = EXCHANGE[char]
                gauge_term(self.base, 3*site, 3*site+state, g)
        tunable = {(0, 2): 0, (0, 5): 1, (4, 1): 2}
        edges = list(chain(zip([0, 2, 3, 4], [2, 3, 4, 1]), zip([0, 5, 6, 7], [5, 6, 7, 1]),
                           zip(range(8, 39), range(9, 40))))
        if connected:
            edges.append((1, 8))
        for u, v in edges:
            matrix = self.bonds[tunable[u, v]] if (u, v) in tunable else self.base
            for j in range(3):
                gauge_term(matrix, 3*u+j, 3*v+j, -1.)
        loss = np.arange(3*START, N)
        self.base[loss, loss] -= KAPPA/2

    def generator(self, weights):
        return self.base + np.tensordot(weights, self.bonds, axes=1)


def bartels_stewart(t, z, rhs):
    y, scale, code = dtrsyl(t, t, z.T @ rhs @ z, tranb="T")
    if code or scale < 1e-250:
        raise ArithmeticError(f"Unresolved reduced Sylvester equation (info={code}, scale={scale})")
    out = (z @ y @ z.T) / scale
    return (out + out.T) / 2


def decompose(k):
    t, z = schur(k, output="real")
    rates = eigvals(t).real
    if np.max(rates) > 1e-9 or np.any((rates < -1e-12) & (rates >= -1e-9)):
        raise ArithmeticError("Bright and neutral numerical modes are not separated.")
    dim = int(np.count_nonzero(rates < -1e-9))
    if dim < N:
        t, z, sorted_dim = schur(k, output="real", sort=lambda wr, wi: wr < -1e-9)
        if sorted_dim != dim or np.linalg.norm(t[:dim, dim:]) > 1e-8:
            raise ArithmeticError("Unresolved joint reducing subspace for dark modes.")
        t, z = t[:dim, :dim], z[:, :dim]
    return t, z, rates


