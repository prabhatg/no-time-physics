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
    z = ray(A, [seq])[0]
    prob = z.imag ** 2
    if rival:
        prob = sum((math.sin(theta(A, v)) ** 2 for v in seq))
    val = force_mark(2 * prob, F) if obs else 2 + (F + 2 * prob) * (1 / 9 + 1 / 15)
    return (float(val), log)
