"""Density-refinement check for a possible microscopic bond medium.

Run with Python and NumPy. The medium has eight two-state sites (four pairs).
The signal starts with one excitation. At each tested site, an occupied medium
mode controls a local unitary between the signal and a fresh, empty loss mode.
The exact pure state retains all loss modes; no random branch is selected.
Event order supplies the circuit wiring. No elapsed duration enters a gate.

This checks a local ingredient. It does not compute rod or reunion trajectories.
"""
import math
import numpy as np

PAIRS = 4
N_SITES = 2 * PAIRS
BASIS = np.arange(1 << N_SITES)
OCCUPATION = np.array([n.bit_count() for n in BASIS])


def exchange(state, left, right, angle):
    """A local hop mixes |10> with |01> and leaves |00> and |11> intact."""
    a = BASIS[((BASIS >> left) & 1 == 1) & ((BASIS >> right) & 1 == 0)]
    b = a ^ (1 << left) ^ (1 << right)
    x, y = state[a].copy(), state[b].copy()
    c, s = math.cos(angle), -1j * math.sin(angle)
    state[a], state[b] = c * x + s * y, s * x + c * y


def transmission(angles, inspected, extra=False, survival=0.8):
    state = np.zeros((len(BASIS), 1 + len(inspected)), dtype=complex)
    occupied = sum(1 << (2*k) for k in range(PAIRS))
    if extra:
        occupied |= 1 << 1
    state[occupied, 0] = 1.0
    for k, angle in enumerate(angles):
        exchange(state, 2*k, 2*k+1, angle)
    expected = PAIRS + int(extra)
    assert np.all(state[OCCUPATION != expected] == 0)
    c, s = math.sqrt(survival), -1j * math.sqrt(1-survival)
    for bath_mode, site in enumerate(inspected, start=1):
        rows = ((BASIS >> site) & 1).astype(bool)
        x, y = state[rows, 0].copy(), state[rows, bath_mode].copy()
        state[rows, 0] = c*x + s*y
        state[rows, bath_mode] = s*x + c*y
    assert np.isclose(np.vdot(state, state).real, 1, atol=1e-13, rtol=0)
    return float(np.vdot(state[:, 0], state[:, 0]).real)


def main():
    original = list(range(0, N_SITES, 2))
    all_sites = list(range(N_SITES))
    balanced = [math.pi/4] * PAIRS
    cases = {
        'Four excitations, four encounter sites':
            (transmission([0]*PAIRS, original), 0.8**4),
        'Four coherently divided excitations, eight encounter sites':
            (transmission(balanced, all_sites), 0.8**4),
        'Five excitations, the same eight encounter sites':
            (transmission(balanced, all_sites, extra=True), 0.8**5),
        'Four excitations conserved, only one branch of each pair visited':
            (transmission(balanced, original), 0.9**4),
    }
    for name, (observed, expected) in cases.items():
        assert abs(observed-expected) < 1e-13
        print(f'{name}: {observed:.5f}')
    rng = np.random.default_rng(587)
    residuals = []
    for _ in range(100):
        angles = rng.uniform(0, math.pi/2, PAIRS)
        sites = rng.permutation(all_sites).tolist()
        residuals.append(abs(transmission(angles, sites) - 0.8**4))
    assert max(residuals) < 1e-13
    print(f'100 random subdivisions and encounter orders, maximum error {max(residuals):.3g}')


if __name__ == '__main__':
    main()
