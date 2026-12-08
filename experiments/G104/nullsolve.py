"""Independent two-point null geodesics. The synthesized bench alone knows its strain."""
import math
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from tables import clock

TRUE_STRAIN = 1 / 256
PERIOD = 48.0
SPEED = 1 / 3


@lru_cache(maxsize=None)
def grid(order):
    points, weights = np.polynomial.legendre.leggauss(order)
    return (points + 1) / 2, weights / 2


def leg(model, eta, start, direction, length, order):
    """Conserved transverse momentum and nullity impose one monotone residual."""
    points, weights = grid(order)
    dx, dy = direction * length

    def residual(duration):
        phase = 2 * np.pi * (start + duration * points) / PERIOD
        hxx = eta * TRUE_STRAIN * np.cos(phase)
        if model == "scalar":
            hyy = hxx
            hxy = np.zeros_like(hxx)
        elif model == "tensor":
            hyy = -hxx
            hxy = 0.5 * eta * TRUE_STRAIN * np.sin(phase)
        else:
            raise ValueError(model)
        det = (1 + hxx) * (1 + hyy) - hxy * hxy
        factor = duration * weights / det
        mxx = np.dot(factor, 1 + hyy)
        myy = np.dot(factor, 1 + hxx)
        mxy = -np.dot(factor, hxy)
        inverse_form = (myy * dx * dx - 2 * mxy * dx * dy + mxx * dy * dy)
        inverse_form /= mxx * myy - mxy * mxy
        return SPEED * SPEED * duration - inverse_form

    flat = length / SPEED
    duration = brentq(residual, 0.8 * flat, 1.2 * flat, xtol=5e-15, rtol=1e-15)
    return duration, residual(duration)


def shot(case, model, eta, order):
    angle = math.radians(float(case["angle_deg"]))
    direction = np.array([math.cos(angle), math.sin(angle)])
    length = float(case["tiles"])
    start = float(case["emission_A_ticks"])
    outward, r1 = leg(model, eta, start, direction, length, order)
    back, r2 = leg(model, eta, start + outward, -direction, length, order)
    finish = start + outward + back
    row = dict(case, model=model, eta=eta, order=order)
    for prefix, timestamp in (("emit", start), ("return", finish)):
        row.update({f"{prefix}_{key}": value for key, value in
                    zip(("cycle", "cos", "sin"), clock(timestamp))})
    return dict(row, turn_t=start + outward, return_t=finish,
                outward=outward, inward=back, abs_null_residual=max(abs(r1), abs(r2)),
                metric_eigen_lower=1 - abs(eta * TRUE_STRAIN))
