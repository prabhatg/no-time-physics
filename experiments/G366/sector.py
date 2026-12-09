"""Ordered local weak measurements of the clock with every outcome retained."""
from functools import lru_cache
import math

import numpy as np

TITLE = "Repeated weak clock measurements on a revisited guide"
MODEL = """A separate clock qubit starts in +z. At each material contact the outgoing direction rotates it about y by a signed 0.32 rad plus a signed 0.41 rad for a swap. Measure along z on an empty incoming site, x on an occupied one. For meter outcomes ±1 use E±=(I±0.62 σ_axis)/2 and the positive square-root (Lüders) instrument. A single eigenstate at a known site fixes the contrast 0.62; a single rotation on an unmeasured preparation fixes the two given pulse angles. These response laws are held fixed through revisits. Prepare the reference with the same rotations and no weak meters. Full path-state averaging sums all meter outcomes exactly. The auxiliary meters never select the guide's next contact. The model stipulates a two-level Hilbert space, angular scale, ideal meters, free auxiliary probe operations and Born probabilities. No conversion from action to radians is inferred.

Read the final unconditioned x polarization and the signed change of z versus the unmeasured reference. Also read the probability of all + outcomes and its joint probability with a terminal +x projective click. Neither conditional ratio nor discarded-outcome renormalization enters these channels. The last channel is the expectation of the first times last binary meter outcome, with all intervening outcomes summed. A one-contact record has product one. A single measurement of its own eigenstate leaves the unconditioned state fixed; noncommuting rotations and analyzers may distinguish longer records with equal counts. The forecast propagates unnormalized Bloch components by sum, bright-only and signed instrument maps; the evaluator propagates independent real density matrices through explicit Kraus matrices. This quantum measurement model tests which predicted distributions a paid history identifies. The classical route and finite read funding come from the common apparatus."""
STUDIES = [
    ("Clock polarization after unselected weak readings", "Bloch x", "Can the paid receiver predict the final ensemble x projection after both kinds of meter were applied?"),
    ("Signed disturbance of the final z clock", "Bloch z difference", "Can omitting the weak meters reproduce the final z projection within 0.01 on held paths?"),
    ("Probability of a complete bright meter record", "probability", "Does the retained contact record determine the probability that every weak meter gave +1?"),
    ("Bright record and terminal +x click", "joint probability", "Can a reader predict a terminal click jointly with a successful bright string before conditioning?"),
    ("Correlation of first and last weak readings", "signed correlation", "Does the record determine the signed endpoint correlation after all interior meter outcomes are summed?"),
]

STRENGTH = 0.62
DAMPING = math.sqrt(1.0 - STRENGTH**2)


def bloch(state, angle, axis):
    t, x, z = state
    co, si = math.cos(angle), math.sin(angle)
    x, z = co * x + si * z, co * z - si * x
    parallel, transverse = (x, z) if axis else (z, x)
    if axis:
        total = (t, parallel, DAMPING * transverse)
        signed = (STRENGTH * parallel, STRENGTH * t, 0.0)
    else:
        total = (t, DAMPING * transverse, parallel)
        signed = (STRENGTH * parallel, 0.0, STRENGTH * t)
    bright = tuple((a + b) / 2 for a, b in zip(total, signed))
    return total, bright, signed


@lru_cache(maxsize=16)
def kraus(angle, axis):
    co, si = math.cos(angle / 2), math.sin(angle / 2)
    rotation = np.array([[co, -si], [si, co]])
    pauli = np.array([[0., 1.], [1., 0.]]) if axis else np.diag([1., -1.])
    identity = np.eye(2)
    plus, minus = (identity + pauli) / 2, (identity - pauli) / 2
    hi, lo = math.sqrt((1 + STRENGTH) / 2), math.sqrt((1 - STRENGTH) / 2)
    return (hi * plus + lo * minus) @ rotation, (lo * plus + hi * minus) @ rotation


def matrix(state, angle, axis):
    a, b = kraus(angle, axis)
    p, m = a @ state @ a.T, b @ state @ b.T
    return p + m, p, p - m


def readings(events, width, mode):
    update = matrix if mode else bloch
    state = np.diag([1., 0.]) if mode else (1., 0., 1.)
    bright = state
    endpoint = state
    phase = 0.0
    for j, (start, stop, _, cell, _, swap, _, _) in enumerate(events):
        angle = (stop - start) * (0.32 + 0.41 * swap)
        phase += angle
        state = update(state, angle, cell)[0]
        bright = update(bright, angle, cell)[1]
        signed = j == 0 or j + 1 == len(events)
        endpoint = update(endpoint, angle, cell)[2 if signed else 0]
    if mode:
        x = state[0, 1] + state[1, 0]
        z = state[0, 0] - state[1, 1]
        p = np.trace(bright)
        joint = bright.sum() / 2
        corr = np.trace(endpoint)
    else:
        _, x, z = state
        p, bright_x, _ = bright
        joint = (p + bright_x) / 2
        corr = endpoint[0]
    if len(events) == 1:
        corr = 1.0
    return float(x), float(z - math.cos(phase)), float(p), float(joint), float(corr)
