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
    pa = angle(ray(A, [seq])[0]) / theta(A, 1)
    pb = angle(ray(B, [seq])[0]) / theta(B, 1)
    val = 0.0 if rival else pb - pa
    return (float(val), log)
