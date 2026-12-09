import cmath
import math
import numpy as np
from scattering import A, B, C, theta, clock, propagate, angle, fused, force_mark, pair_inversion

def calibrate_aux(k, c):
    from scattering import pair_readings
    c['aux'] = pair_readings(c)
    c['first_is_larger'] = c['sequence'][0] > c['sequence'][1]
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
    if obs:
        gs = seq
    else:
        pair = pair_inversion(*c['aux'])
        if pair is None:
            pair = [0.0, 0.0]
        if k == 'T483' and rival:
            valA = 2 * math.atan(A * c['aux'][0])
            pair = [math.tan(valA / 4) / A] * 2
        gs = sorted(pair, reverse=c['first_is_larger'])
    z = ray(B, [[gs[0], -gs[1]]])[0]
    val = 0.0 if rival else z.imag
    return (float(val), log)
