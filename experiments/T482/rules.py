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
    left, right = ray(B, [seq, c['alt']])
    plate = c['plate']
    gauge = c['gauge']
    if obs:
        authored = np.exp(1j * (gauge + plate)) * left
        physical = np.exp(-1j * gauge) * authored
        val = (abs(physical + 1j * right) ** 2 - abs(physical - 1j * right) ** 2) / 4
    else:
        val = math.sin(clock(B, seq) - clock(B, c['alt']) + plate + (gauge if rival else 0.0))
    return (float(val), log)
