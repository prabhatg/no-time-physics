"""Three-flavor probes and reversal on the finite exchange guide."""
from functools import lru_cache
import numpy as np
from scipy.linalg import expm

TITLE = "Three-flavor appearance under reversal of an occupied profile"
MODEL = (
    "A passive three-flavor probe receives one unit of propagation phase exposure per contact. "
    "Use the standard unitary mixing order U=R23 U13(delta) R12 with angles "
    "(theta12,theta13,theta23)=(0.61,0.28,0.80) rad and delta=1.12 rad. "
    "The vacuum phase eigenvalues per contact are (0,0.27,1.37) radians. "
    "An incoming material cell of occupation n adds diag(0.10+1.35n,0,0) to "
    "the dimensionless Hamiltonian H=U diag(0,0.27,1.37) U†. The frozen empty and "
    "occupied maps prescribe single-contact calibrations. Initial flavor is electron, "
    "with final flavor probabilities from squared amplitudes; the reciprocal control also "
    "prepares muon flavor. The phase-odd contrast compares +delta to -delta while holding "
    "the matter term fixed. This isolates sensitivity to the assigned mixing phase under a fixed "
    "potential; a physical antineutrino would also reverse the matter term. The profile contrast "
    "reverses the sequence of incoming occupations in an auxiliary propagation test. The guide "
    "path probabilities are unchanged. The transpose identity predicts equality of forward "
    "e-to-mu at +delta and reversed mu-to-e at -delta, even for an asymmetric profile. "
    "A uniform profile gives zero profile contrast. Forecasts diagonalize Hermitian H; an "
    "independent matrix exponential builds the scoring propagator. The guide supplies the "
    "layer order and equal exposures; the phase splittings, matter coefficients, mixing angles, "
    "complex phase, coherent unitary evolution and Born rule are inputs. No absolute "
    "neutrino mass, measured oscillation data, fundamental time or detector efficiency is inferred."
)
STUDIES = [
    ("Electron-to-muon appearance on the finite specimen", "probability",
     "Does a paid count identify the returned muon-flavor probability to 0.01?"),
    ("Electron-to-tau appearance on the same specimen", "probability",
     "Does the same record suffice for the held-out tau analyzer?"),
    ("Phase-odd appearance at fixed matter potential", "probability difference",
     "Can the signed change of e-to-mu appearance under phase conjugation be recovered from counts?"),
    ("Forward-minus-reversed profile appearance", "probability difference",
     "Can reversal change e-to-mu appearance although the occupied-contact count is fixed?"),
    ("Reciprocal flavor control with reversed profile and phase", "probability difference",
     "Does forward e-to-mu equal phase-conjugate reversed mu-to-e within 0.01?"),
]

@lru_cache(maxsize=8)
def layer(occupied, sign, mode):
    a, b, c = .61, .28, .80
    phase = np.exp(1j * sign * 1.12)
    r12 = np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]])
    u13 = np.array([[np.cos(b), 0, np.sin(b) * phase.conjugate()], [0, 1, 0],
                    [-np.sin(b) * phase, 0, np.cos(b)]])
    r23 = np.array([[1, 0, 0], [0, np.cos(c), np.sin(c)], [0, -np.sin(c), np.cos(c)]])
    mixing = r23 @ u13 @ r12
    h = (mixing * [0., .27, 1.37]) @ mixing.conj().T + np.diag([.10 + 1.35*occupied, 0., 0.])
    if mode:
        return expm(-1j*h)
    eigenvalues, vectors = np.linalg.eigh(h)
    return (vectors * np.exp(-1j*eigenvalues)) @ vectors.conj().T


@lru_cache(maxsize=8192)
def probability_matrix(profile, sign, mode):
    op = np.eye(3, dtype=complex)
    for occupied in profile:
        op = layer(occupied, sign, mode) @ op
    return np.abs(op)**2


def readings(events, width, mode):
    profile = tuple(event[3] for event in events)
    forward = probability_matrix(profile, 1, mode)
    conjugate = probability_matrix(profile, -1, mode)
    reverse = probability_matrix(profile[::-1], 1, mode)
    reciprocal = probability_matrix(profile[::-1], -1, mode)
    p = forward[1, 0]
    return tuple(map(float, (p, forward[2, 0], p-conjugate[1, 0],
                             p-reverse[1, 0], p-reciprocal[0, 1])))
