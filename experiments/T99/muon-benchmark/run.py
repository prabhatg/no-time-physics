"""Evaluate a fixed carrier-phase hazard using the reported ring kinematics."""
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq


def speed(gamma):
    return math.sqrt(1.0 - 1.0 / gamma**2)


def phase_rate(theta, gamma):
    v = speed(gamma)
    if v > math.cos(theta):
        return None
    k = math.asin(math.sqrt(gamma**2 - 1.0) * math.tan(theta))
    w = math.asin(gamma * math.sin(theta))
    return (w - v*k) / theta


def independent_rate(theta, gamma):
    v = speed(gamma)
    coin = np.array([[math.cos(theta), -math.sin(theta)],
                     [math.sin(theta), math.cos(theta)]])
    def spectrum(k):
        unitary = np.diag(np.exp([-1j*k, 1j*k])) @ coin
        eigenvalues, modes = np.linalg.eig(unitary)
        band = np.argmin(np.angle(eigenvalues))
        populations = abs(modes[:, band])**2
        return -np.angle(eigenvalues[band]), populations[0] - populations[1]
    k = brentq(lambda k: spectrum(k)[1] - v, 0.0, math.pi/2, xtol=1e-13)
    return (spectrum(k)[0] - v*k) / theta


def evaluate(label, angle, factor, rate, settings):
    g = settings["gamma"]
    r = rate(g)
    row = dict(model=label, rest_angle_rad=angle, refinement=factor,
               reachable=int(r is not None), rate=r, lifetime_us=None,
               measured_us=settings["positive_ring_lifetime_us"], residual_us=None,
               combined_sigma_us=None, standardized=None, two_sigma_compatible=None,
               independent_rate_error=None)
    if r is None:
        return row
    rest = settings["rest_lifetime_us"]
    h = 1e-3
    derivative = rest * (1/rate(g+h) - 1/rate(g-h)) / (2*h)
    predicted = rest/r
    delta = predicted-row["measured_us"]
    sigma = math.hypot(settings["ring_sigma_us"], settings["rest_sigma_us"]/r,
                       derivative * settings["gamma_sigma"])
    z = delta/sigma
    row.update(lifetime_us=predicted, residual_us=delta, combined_sigma_us=sigma,
               standardized=z, two_sigma_compatible=int(abs(z) < settings["conditional_standardized_residual_threshold"]))
    if label == "local_phase":
        row["independent_rate_error"] = abs(r-independent_rate(angle/factor, g))
        assert row["independent_rate_error"] < 1e-9
    return row


def main():
    settings = json.loads(Path(__file__).with_name("inputs.json").read_text())
    rows = [evaluate("Lorentz", None, None, lambda g: 1/g, settings),
            evaluate("lab_rate", None, None, lambda g: 1.0, settings)]
    for angle in settings["rest_angles_rad"]:
        for factor in settings["refinements"]:
            rows.append(evaluate("local_phase", angle, factor,
                                 lambda g: phase_rate(angle/factor, g), settings))
    with Path(sys.argv[1]).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
