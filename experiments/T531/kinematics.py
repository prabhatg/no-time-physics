"""Null intersections in an inertial chart, independent of optical-integral forecasts."""
from math import sqrt, hypot, asinh, exp, cosh, sinh, tanh
from scipy.integrate import quad
from scipy.optimize import brentq


def position(a, t):
    return a*t*t/(hypot(1, a*t)+1)


def root(fun):
    hi = 0.125
    while fun(hi) < 0:
        hi *= 2
    return brentq(fun, 0, hi, xtol=3e-14)


def expose(sequence, length=1.0):
    rapidity = lab_time = lab_x = 0.0
    rows = []
    for g in sequence:
        a = g/length
        far_a = a/(1+g)
        hit = root(lambda t: t-length-position(far_a,t))
        end = root(lambda t: t+position(a,t)-2*hit)
        x_end = position(a,end)
        proper = quad(lambda t: 1/hypot(1,a*t), 0,end, epsabs=2e-13)[0]
        # Ending Fermi slice intersects the two worldlines at equal velocity.
        far_end = end*(1+g)
        far_proper = quad(lambda t: 1/hypot(1,far_a*t),0,far_end)[0]
        d_eta = asinh(a*end)
        v_hit = far_a*hit/hypot(1,far_a*hit)
        f_hit = sqrt((1-v_hit)/(1+v_hit))
        # Elastic reflection at far mirror and rear Doppler at return.
        f_back = f_hit*f_hit*exp(d_eta)
        lab_time += cosh(rapidity)*end+sinh(rapidity)*x_end
        lab_x += sinh(rapidity)*end+cosh(rapidity)*x_end
        rapidity += d_eta
        rows.append(dict(proper=proper,far_proper=far_proper,lab_time=lab_time,
                         lab_x=lab_x,a=a,far_a=far_a,eta=rapidity,d_eta=d_eta,
                         mirror_color=f_hit,returned_color=f_back,
                         reflection_lab_t=hit,return_segment_t=end))
    return rows
