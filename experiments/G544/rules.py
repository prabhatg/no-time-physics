import cmath
import math
import numpy as np
from scattering import A, B, C, theta, clock, propagate, angle, fused, force_mark, pair_inversion

def calibrate_aux(k, c):
    from scattering import pair_readings
    return c

def readings(k, c, rival=False, numeric=False):
    seq = c['sequence']
    F = c['load']
    seed = c['label_seed']
    obs = numeric
    log = {}

    def ray(s, legs):
        if obs:
            zs, trace = propagate(s, legs, seed)
            log['scatter_' + str(s)] = dict(trace=trace, IQ=[[z.real, z.imag] for z in zs])
            return zs
        return [cmath.exp(1j * clock(s, leg)) for leg in legs]
    a, b = c['springs']
    c0, d = c['other_springs']
    if obs:
        M = np.array([[a + b, 0, -b], [0, c0 + d, -d], [-b, -d, b + d]])
        marks = np.linalg.solve(M, [0.0, 0.0, F])
        val = 1 + marks[0]
        log['displacements'] = marks.tolist()
        log['both_clocks'] = [angle(ray(s, [seq])[0]) for s in (A, B)]
    else:
        tip = F / (a * b / (a + b) + c0 * d / (c0 + d))
        val = 1 + tip * (0.5 if rival else b / (a + b))
    return (float(val), log)
