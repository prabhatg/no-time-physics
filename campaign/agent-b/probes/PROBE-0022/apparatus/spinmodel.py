"""Agent B · PROBE-0001 · sealed apparatus, spin and pointer dynamics.

Full product space: probe spin-1/2 (x) source spin-J (x) pointer qubit, carried
separately on the bypass arm and on the active arm of a balanced interferometer.
Written independently of supplements/B217-coherent-echo/matrix.py and of Agent A's
LAW-0001 apparatus (neither was opened while writing this file).

Conventions (shared with the public contract):
  * source index 0 is m = J (unmarked label 0); every other m is recoiled label 1
  * kappa = <u|v>, u = pointer after the marker on label 0, v on label 1
  * a positive arm phase advances the ACTIVE arm: arm amplitude *= exp(+i phase)
  * dark (negative) port amplitude = (bypass - active)/sqrt(2) after a balanced splitter
  * angles in radians, probabilities dimensionless
Supplied physics: SU(2) addition, the contact acting as phases on the two total-spin
sectors, unitary marker, Born rule.  No clock time, length, energy or action scale enters.
"""
import numpy as np


def spin_matrices(J):
    dim = int(round(2 * J + 1))
    m = J - np.arange(dim)
    raising = np.zeros((dim, dim))
    for col in range(1, dim):
        raising[col - 1, col] = np.sqrt(J * (J + 1) - m[col] * (m[col] + 1))
    return m, raising, raising.T.copy(), np.diag(m)


def contact(J, upper_phase, lower_phase):
    """exp(i upper) P_{J+1/2} + exp(i lower) P_{J-1/2} from the Casimir identity
    P_+ = (sigma.S + J + 1)/(2J + 1); no eigen-decomposition is used."""
    _, s_up, s_dn, s_z = spin_matrices(J)
    dim = s_z.shape[0]
    half_up = np.array([[0.0, 1.0], [0.0, 0.0]])
    sigma_dot_s = (np.kron(np.diag([1.0, -1.0]), s_z)
                   + np.kron(half_up, s_dn) + np.kron(half_up.T, s_up))
    p_plus = (sigma_dot_s + (J + 1) * np.eye(2 * dim)) / (2 * J + 1)
    assert np.allclose(p_plus @ p_plus, p_plus, atol=1e-13)
    return np.exp(1j * upper_phase) * p_plus + np.exp(1j * lower_phase) * (np.eye(2 * dim) - p_plus)


def labels(J):
    """label of each probe(x)source basis row: 0 when the source is at m = J."""
    dim = int(round(2 * J + 1))
    return np.tile((np.arange(dim) != 0).astype(int), 2)


def marker_unitaries(eta, phi):
    """U0 on label 0 is the identity; U1 on label 1 rotates the pointer by eta and
    multiplies by exp(i phi).  kappa = exp(i phi) cos(eta)."""
    u0 = np.eye(2, dtype=complex)
    u1 = np.exp(1j * phi) * np.array([[np.cos(eta), -np.sin(eta)], [np.sin(eta), np.cos(eta)]], dtype=complex)
    return u0, u1


def apply_marker(psi, lab, unitaries):
    out = psi.copy()
    for value, unitary in enumerate(unitaries):
        rows = lab == value
        out[rows] = out[rows] @ unitary.T
    return out


def apply_label_phase(psi, lab, chi):
    out = psi.copy()
    out[lab == 1] *= np.exp(1j * chi)
    return out


def basis_state(J, probe, source_index):
    dim = int(round(2 * J + 1))
    psi = np.zeros((2 * dim, 2), dtype=complex)
    psi[probe * dim + source_index, 0] = 1.0
    return psi


INITIAL = [(0, 0), (1, 0), (0, 1), (1, 1)]  # (probe 0=up/1=down, source index 0:m=J, 1:m=J-1)


def arm_states(J, c1, c2, marker, label_phase, arm_kick, probe, source_index):
    """Return (bypass, active) probe(x)source(x)pointer amplitudes for one initial
    product basis state, each normalised to one (the 1/sqrt(2) of the first splitter
    is applied by the caller).  marker=None means the coupling is shuttered."""
    lab = labels(J)
    start = basis_state(J, probe, source_index)
    unit = (np.eye(2, dtype=complex),) * 2 if marker is None else marker
    bypass = apply_marker(start, lab, unit)
    active = c1 @ start
    active = apply_marker(active, lab, unit)
    if label_phase:
        active = apply_label_phase(active, lab, label_phase)
    active = c2 @ active
    if marker is not None and arm_kick:
        active = active * np.exp(1j * arm_kick)
    return bypass, active


def interferometer_coefficients(J, c1, c2, marker, label_phase, arm_kick):
    """For the four initial basis states k and recoil outcome rho:
    base[k, rho] = (|P_rho bypass|^2 + |P_rho active|^2)/4 and w[k, rho] = <bypass|P_rho|active>/2,
    so that P(dark, rho) = base - Re(E w), P(bright, rho) = base + Re(E w) with E = exp(i arm phase)."""
    lab = labels(J)
    base = np.zeros((4, 2))
    w = np.zeros((4, 2), dtype=complex)
    for k, (probe, src) in enumerate(INITIAL):
        bypass, active = arm_states(J, c1, c2, marker, label_phase, arm_kick, probe, src)
        for rho in (0, 1):
            rows = lab == rho
            base[k, rho] = (np.vdot(bypass[rows], bypass[rows]).real + np.vdot(active[rows], active[rows]).real) / 4
            w[k, rho] = np.vdot(bypass[rows], active[rows]) / 2
    return base, w


def single_arm_recoil(J, c1, c2, marker, label_phase):
    """Probability that the source ends recoiled when the whole probe is routed through
    the active arm, for the four initial basis states."""
    lab = labels(J)
    out = np.zeros(4)
    for k, (probe, src) in enumerate(INITIAL):
        _, active = arm_states(J, c1, c2, marker, label_phase, 0.0, probe, src)
        out[k] = np.vdot(active[lab == 1], active[lab == 1]).real
    return out


def initial_weights(q, depol):
    """Weights of INITIAL for down-fraction q (array) and source depolarisation depol."""
    q = np.asarray(q, dtype=float)
    return np.stack([(1 - q) * (1 - depol), q * (1 - depol), (1 - q) * depol, q * depol], axis=-1)
