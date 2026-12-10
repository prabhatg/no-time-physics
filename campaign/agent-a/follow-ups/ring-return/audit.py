"""Check the mixed-coordinate propagator against a two-site-index Hamiltonian on a small ring."""
import numpy as np
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import expm_multiply

import run


def cartesian(psi):
    x, y = np.indices(psi.shape)
    return psi[x, (y-x) % len(psi)]


n = 20
run.N = n
run.K = 2 * np.pi * np.fft.fftfreq(n)
hop = -np.roll(np.eye(n), 1, axis=0) - np.roll(np.eye(n), -1, axis=0)
kinetic = kron(hop, eye(n)) + kron(eye(n), hop)
contact = diags(np.eye(n).ravel())
for u in (2.998, 3, 3.002, 6):
    band = run.band(u)
    H = kinetic - u * contact
    for momentum in (-.65, .40):
        a = run.weights(momentum, .33)
        psi = cartesian(run.packet(band, a, 0)).ravel()
        t = 7.25
        direct = expm_multiply(-1j * t * H, psi)
        mixed = cartesian(run.packet(band, a, t)).ravel()
        error = np.linalg.norm(mixed-direct)
        print(f"u={u:.3f} K={momentum:+.2f} L2 error {error:.3e}")
        assert error < 1e-11
