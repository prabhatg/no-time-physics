import cmath
import math
import numpy as np
from scattering import A, B, C, theta, clock, propagate, angle, fused, force_mark, pair_inversion

def calibrate_aux(k, c):
    from scattering import pair_readings
    c['aux'] = [math.tan(clock(s, c['sequence']) / 2) / s for s in (A, B)]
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
        out = []
        for x in seq:
            rest = 1 + 0.42 * x * x
            out.append(np.linalg.solve(np.array([[8.0]]), [8 * rest + F])[0])
        val = sum(out)
        log['segment_marks'] = out
        log['clock_witness'] = [angle(ray(s, [seq])[0]) for s in (A, B)]
    else:
        xs = c['material_survey'] if not rival else c['matched_reference']
        val = sum((1 + 0.42 * x * x + F / 8 for x in xs))
    return (float(val), log)
