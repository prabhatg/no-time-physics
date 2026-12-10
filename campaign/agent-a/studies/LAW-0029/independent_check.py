"""Cross-check the axial Fourier forecast by periodic shooting."""
import math

import numpy as np
from scipy.integrate import solve_ivp

from forecast import A, SETTINGS, root_factor


def propagate(a, q, initial, forcing, samples=None):
    def dynamics(t, state):
        x, velocity = state
        return velocity, forcing - (a - 2*q*math.cos(2*t))*x

    return solve_ivp(dynamics, (0, math.pi), initial, t_eval=samples,
                     rtol=2e-12, atol=2e-13, method="DOP853").y


def monodromy(a, q):
    return np.column_stack([propagate(a, q, initial, 0)[:, -1]
                            for initial in [(1, 0), (0, 1)]])


for name, q in SETTINGS.items():
    axial = monodromy(A, q)
    radial = monodromy(-A/2, -q/2)
    for matrix in (axial, radial):
        assert abs(np.linalg.det(matrix) - 1) < 1e-10
        assert abs(np.trace(matrix)) < 2
    drift = propagate(A, q, (0, 0), 1)[:, -1]
    initial = np.linalg.solve(np.eye(2) - axial, drift)
    points = np.linspace(0, math.pi, 1025)
    position, velocity = propagate(A, q, initial, 1, points)
    assert max(abs(np.array([position[-1], velocity[-1]]) - initial)) < 1e-9
    acceleration = 1 - (A - 2*q*np.cos(2*points))*position
    ratio = 2 * np.linalg.norm(velocity[:-1]) / np.linalg.norm(acceleration[:-1])
    error_hz = abs(ratio-root_factor(A, q, 12))*14_350_000
    assert error_hz < 0.0001
    print(f"{name}: axial trace {np.trace(axial):+.8f}, "
          f"ideal radial trace {np.trace(radial):+.8f}, "
          f"root discrepancy {error_hz:.3g} Hz")
