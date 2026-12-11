#!/usr/bin/env python3
"""PROBE-0035 · prototype checks (not frozen, not scored): (a) the echo phase is independent of the energy splitting
(field strength x gyromagnetic factor); (b) a figure-of-eight loop with zero net solid angle gives no advance even though
it is traversed; (c) a doubly wound circle gives twice the single phase."""
import numpy as np, json
from spin_loop import echo_phase, circle, solid_angle
def fig8(theta):
    # two lobes traced in opposite senses about +z: net solid angle zero
    def p(u):
        if u < 0.5: ph = 2 * np.pi * (2 * u)
        else: ph = -2 * np.pi * (2 * u - 1)
        return np.array([np.sin(theta) * np.cos(ph), np.sin(theta) * np.sin(ph), np.cos(theta)])
    return p
res = {}
ref = {s: echo_phase(s, circle(1e-9), 200.0, 1.0, 400)[0] for s in (0.5, 1.0)}
w_ = lambda s, ph: float(np.angle(np.exp(1j * (ph - ref[s]))))
res["energy_independence_s=1/2_theta=0.9"] = {str(w): w_(0.5, echo_phase(0.5, circle(0.9), w, 1.0, 6000)[0]) for w in (150.0, 300.0, 600.0)}
p8 = fig8(0.9); res["figure_of_eight_solid_angle"] = solid_angle(p8)
res["figure_of_eight_phase_s=1/2"] = w_(0.5, echo_phase(0.5, p8, 300.0, 1.0, 8000)[0])
res["double_winding_vs_single_s=1/2_theta=0.4"] = [w_(0.5, echo_phase(0.5, circle(0.4, 2), 300.0, 1.0, 8000)[0]), w_(0.5, echo_phase(0.5, circle(0.4), 300.0, 1.0, 8000)[0])]
print(json.dumps(res, indent=1))
