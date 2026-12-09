"""Phase transfer from two local calibration contacts."""
import math
from functools import lru_cache

import numpy as np

TITLE = "Which paid record predicts both quadratures of a returning clock?"
MODEL = (
    "An independent rotor advances 0.31 rad per contact plus 0.26 rad per swap. "
    "A +z spin receives the same rotation magnitude about x on an empty cell. "
    "An occupied cell tips the axis toward z by 0.45 rad (main specimen), "
    "0.03 rad (small tilt), or zero (aligned control). For each specimen the "
    "forecast uses one ideal occupied calibration contact: applying the known "
    "0.31-rad pulse to a +y probe gives a Bloch vector with x,z components "
    "(-sin(epsilon)sin(0.31),cos(epsilon)sin(0.31)). Their ratio with signs "
    "sets the occupied axis once. Pulse gain, rotation law, known x-z plane, "
    "preparations, phase per exchange, Born readout and noiseless calibration "
    "are supplied. The calibration is synthetic. On each held path a Bloch-vector "
    "composition forecasts both quadratures; a spinor evaluator propagates the "
    "prescribed two-state unitaries independently. The empty-only forecast is "
    "(-sin(phi),cos(phi)). Its residual is max absolute error over y,z; aligned "
    "residual must vanish to solver tolerance. The ideal mark-array reading is "
    "the largest visited site index including launch, in unit guide edges. "
    "The ordered and counting readers have the common separately specified fuel "
    "and capacity rules. A quadrature is a state expectation for a specified "
    "funded history, measurable by repeating that preparation. One calibration "
    "per specimen supplies its axis; excitation conservation alone does not."
)
STUDIES = [
    ("Returned spin y from a paid material record", "Bloch y",
     "Does an occupied-contact count secure a 0.01 individual y guarantee across held revisits?"),
    ("Returned spin z from the same paid record", "Bloch z",
     "Does the second quadrature also stay identifiable to 0.01 when exchanges change the material?"),
    ("Two-quadrature error of the empty-only calibration", "quadrature error",
     "Does the rotor alone predict both spin components within 0.01 on every funded history at tilt 0.45?"),
    ("Small-tilt transfer and aligned symmetry control", "quadrature error",
     "Does a 0.03-rad tilt remain within 0.01 in both components on the new paths, with zero aligned residual?"),
    ("Independent furthest mark during paid recording", "guide edges",
     "Can each paid reader identify the furthest independent rod mark despite its recording limitations?"),
]


@lru_cache(None)
def calibration_axis(tilt):
    # Components of the synthetic one-pulse, +y calibration measurement.
    calibration_x = -math.sin(tilt) * math.sin(0.31)
    calibration_z = math.cos(tilt) * math.sin(0.31)
    fitted = math.atan2(-calibration_x, calibration_z)
    return math.cos(fitted), math.sin(fitted)


@lru_cache(None)
def propagate(word, tilt, mode):
    if mode == 0:
        x, y, z = 0.0, 0.0, 1.0
        for occupied, swap in word:
            nx, nz = calibration_axis(tilt) if occupied else (1.0, 0.0)
            a = 0.31 + 0.26 * swap
            c, s = math.cos(a), math.sin(a)
            proj = nx*x + nz*z
            x, y, z = (x*c - nz*y*s + nx*proj*(1-c),
                       y*c + (nz*x - nx*z)*s,
                       z*c + nx*y*s + nz*proj*(1-c))
        return y, z
    u, v = 1+0j, 0j
    for occupied, swap in word:
        eps = occupied * tilt
        nx, nz = math.cos(eps), math.sin(eps)
        half = (0.31 + 0.26 * swap) / 2
        c, s = math.cos(half), math.sin(half)
        u, v = ((c-1j*nz*s)*u - 1j*nx*s*v,
                -1j*nx*s*u + (c+1j*nz*s)*v)
    return float(2*(u.conjugate()*v).imag), abs(u)**2 - abs(v)**2


def readings(events, width, mode):
    word = tuple((e[3], e[5]) for e in events)
    phase = 0.31*len(word) + 0.26*sum(swap for _, swap in word)
    baseline_y, baseline_z = -math.sin(phase), math.cos(phase)

    def discrepancy(y, z):
        return max(abs(y-baseline_y), abs(z-baseline_z))

    y, z = propagate(word, 0.45, mode)
    assert discrepancy(*propagate(word, 0.0, mode)) < 1e-10
    small = discrepancy(*propagate(word, 0.03, mode))
    if mode:
        marked = np.zeros(width+1, dtype=bool)
        marked[1] = True
        for x, dest, *_ in events:
            marked[x] = marked[dest] = True
        rod = int(np.flatnonzero(marked)[-1])
    else:
        rod = max([1] + [max(e[0], e[1]) for e in events])
    return y, z, discrepancy(y, z), small, float(rod)
