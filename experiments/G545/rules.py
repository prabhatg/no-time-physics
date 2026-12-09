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
    if obs:
        taps = []
        for q in gs:
            taps.append(ray(A, [[q]])[0].imag ** 2)
    else:
        taps = [math.sin(theta(A, q)) ** 2 for q in gs]
    p1 = taps[0]
    p2 = (1 - p1) * taps[1]
    val = 2 + F / 9 + (p1 / 3 + p2 / 11 if not rival else (p1 + p2) * (1 / 3 + 1 / 11) / 2)
    log['absorption'] = [p1, p2]
    return (float(val), log)
