"""A post-return acoustic echo and a suspended material scale."""
from functools import lru_cache
import math

import numpy as np

TITLE = "Can a returned sound pulse read the length of a loaded material rod?"
MODEL = (
    "After a funded return the excitation mask prepares a separate vertical chain, "
    "clamped at mark zero, with one spring and bead per guide cell. Probe the prefix "
    "ending at the furthest visited mark. For the mechanical preparation the full "
    "width of the chain stays suspended, even beyond that mark. Segment j has "
    "rest length 1+0.12 n_j, stiffness 4/(1+0.4 n_j), and bead weight 0.04+0.18 n_j. "
    "External tip tension is 0.50 (force units); equilibrium length is rest length "
    "plus local tension divided by stiffness. The clamp pays the load. A separate "
    "transverse acoustic witness has prescribed uniform-per-segment linear density "
    "0.70+0.40 n_j in the stretched state and wave speed sqrt(tension/density). "
    "An ideal matched ray reads twice the direct transit time to the selected "
    "mark. Interface delays, temperature drift and acoustic backreaction are set "
    "to zero. The empty calibration specimen has the same full width, bead "
    "self-weights and tip tension. Its echo-to-length coefficient is calibrated "
    "at the same mark, then transferred unchanged to the loaded specimen. "
    "The independent ruler directly reads equilibrium coordinate separation from "
    "the clamp. The optical clock uses supplied light speed 3 and the same path "
    "length. Acoustic and optical echo times are distinct observables, with the "
    "optical channel dependent on length by construction. All quantities are in "
    "adopted mechanical units. Uniform reference units, rest lengths, masses, "
    "spring constants, tensions and wave laws are inputs. The second evaluator "
    "solves the nodal equilibrium linear system and obtains transit time from "
    "the derivative of propagation phase at a supplied unit angular frequency."
)
STUDIES = [
    ("Return echo through a loaded material chain", "acoustic time",
     "Does the paid record predict the transit time through cells deformed by the final excitation pattern?"),
    ("Optical-clock return from the same mark", "optical time",
     "Is the independent optical clock sensitive to patterns aliased by a paid record?"),
    ("Loaded clamp-to-mark distance", "length",
     "Does a paid record predict equilibrium ruler length to 0.01 when material is redistributed?"),
    ("Error after transferring the empty acoustic calibration", "signed length",
     "Does the matched-mark empty echo-to-length calibration transfer with signed residual within ±0.01?"),
    ("Signed displacement of the marked endpoint", "length change",
     "Can the reader recover the sign and magnitude of the endpoint shift relative to the initial specimen?"),
]


@lru_cache(None)
def probe(width, stop, mask, mode):
    occ = [(mask >> j) & 1 for j in range(1, width+1)]
    rest = np.array([1+0.12*n for n in occ])
    stiffness = np.array([4/(1+0.4*n) for n in occ])
    weight = np.array([0.04+0.18*n for n in occ])
    density = np.array([0.70+0.40*n for n in occ])
    if mode == 0:
        tension = 0.50 + np.cumsum(weight[::-1])[::-1]
        segment = rest + tension/stiffness
        length = float(sum(segment[:stop]))
        echo = 2*sum(float(segment[j])*math.sqrt(density[j]/tension[j])
                     for j in range(stop))
    else:
        # Difference operator from unclamped nodal coordinates to bond lengths.
        diff = np.eye(width) - np.diag(np.ones(width-1), -1)
        loads = weight.copy()
        loads[-1] += 0.50
        nodes = np.linalg.solve(diff.T @ np.diag(stiffness) @ diff,
                                loads + diff.T @ (stiffness*rest))
        segment = diff @ nodes
        tension = stiffness*(segment-rest)
        assert np.max(np.abs(diff.T @ tension - loads)) < 1e-10
        length = float(nodes[stop-1])
        # Nondispersive one-way phase at omega=0 and omega=1.
        phase_unit = np.dot(segment[:stop], 1/np.sqrt(tension[:stop]/density[:stop]))
        echo = 2*float(phase_unit)
    return length, echo


def readings(events, width, mode):
    stop = max([1] + [max(e[0], e[1]) for e in events])
    initial, final = events[0][6], events[-1][7]
    length, echo = probe(width, stop, final, mode)
    initial_length, _ = probe(width, stop, initial, mode)
    empty_length, empty_echo = probe(width, stop, 0, mode)
    return echo, 2*length/3, length, echo*empty_length/empty_echo-length, length-initial_length
