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
    legs = c['rails']
    if obs:
        from heapq import heappush, heappop
        edges = {}
        end = 1
        for i, leg in enumerate(legs):
            last = 0
            for j, (length, stiffness) in enumerate(leg):
                target = end if j == len(leg) - 1 else 10 + i * 10 + j
                edges.setdefault(last, []).append((target, length + F / stiffness))
                last = target
        todo = [(0.0, 0)]
        while todo:
            d, node = heappop(todo)
            if node == end:
                break
            for next_node, width in edges[node]:
                heappush(todo, (d + width, next_node))
        val = d
        log['settled_distance'] = d
        log['clock_sums'] = [angle(ray(s, [seq])[0]) for s in (A, B)]
    else:
        sums = [sum((l + F / h for l, h in leg)) for leg in legs]
        val = sums[min(range(len(legs)), key=lambda i: len(legs[i]))] if rival else min(sums)
    return (float(val), log)
