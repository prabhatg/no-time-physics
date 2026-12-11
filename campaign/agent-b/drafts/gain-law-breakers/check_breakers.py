#!/usr/bin/env python3
"""Agent B · draft check (no count, not a study, not frozen) of three ways to break the PROBE-0037 gain-law collision.
The collision: channels Z, L, V with exponents 0, 1, 2 and gains (1, r, r^2) give exactly the counts of a scale change by r.
World X: scale a = r, common gain g.  World Y: scale a = 1, gains g (1, r, r^2) on (Z, L, V).  Same expected counts.
Each breaker adds one datum; the check asks whether X and Y then separate, and what new mimic remains.
Usage: python3 check_breakers.py  (standard library plus numpy; seeded)"""
import json, math
import numpy as np
rng = np.random.default_rng(20261211)
r, g = 1.2, 0.85
out = {}
# --- 1. coincidence-measured efficiency: L-births emit a pair seen by detector L and by a witness W (gain g_W, exponent 1)
#     singles n_L = g_L b a, n_W = g_W b a, coincidences n_c = g_L g_W b a  ->  g_L = n_c / n_W, free of a and b
def coinc(a, gL, gW, b=2.0e6):
    nL, nW, nc = rng.poisson(gL * b * a), rng.poisson(gW * b * a), rng.poisson(gL * gW * b * a)
    gL_hat = nc / nW; a_hat = nL / (gL_hat * b)
    return dict(gL_hat=gL_hat, a_hat=a_hat)
X = coinc(a=r, gL=g, gW=g); Y = coinc(a=1.0, gL=g * r, gW=g)
out["1_coincidence"] = dict(X_true_scale=r, Y_true_scale=1.0, X=X, Y=Y,
    reading="the measured L efficiency differs by r between worlds, so the scale read from L separates X (about %.3f) from Y (about %.3f)" % (X["a_hat"], Y["a_hat"]),
    remaining_mimic="the pair-production rate per unit interval (a source law): a world where L-births make fewer pairs per event cannot be told from a lower witness gain unless the witness is itself calibrated by a second coincidence")
# --- 2. detector exchange: three detectors (gains gd) each read each channel in turn: n_dk = gd * b_k * a^k
b = np.array([2.5e5, 2.0e5, 3.0e5]); k = np.array([0, 1, 2])
def swap(a, gd, gk=np.ones(3)):
    n = np.array([[gd[d] * gk[j] * b[j] * a ** k[j] for j in range(3)] for d in range(3)])   # expectation
    # same detector, channels L over Z: a = (n_dL/b_L)/(n_dZ/b_Z) for each detector
    return [float((n[d, 1] / b[1]) / (n[d, 0] / b[0])) for d in range(3)]
gd = np.array([0.8, 0.9, 1.1])
out["2_detector_exchange"] = dict(
    gains_attached_to_detectors=dict(X=swap(r, gd), Y_with_detector_gains_r_pattern=swap(1.0, gd * np.array([1, r, r * r])),
        reading="with gains attached to detectors, every detector reads the scale of its world (X gives r, Y gives 1): the (1, r, r^2) pattern cannot follow a channel when detectors are exchanged"),
    gains_attached_to_channels=dict(X=swap(r, gd), Y=swap(1.0, gd, gk=np.array([1, r, r * r])),
        reading="if the factor follows the channel whatever the detector, it is no longer a gain: it is a channel-specific production change, the source-law question"))
# --- 3. internal-length channel: intensity across a window, I(x) = cos^2(pi x a / lam); zeros sit at x = lam (m + 1/2) / a.
#     A detector response R(I) that is monotone with R(0) = 0 (gain, dead time, saturation) keeps every zero in place.
def zeros_found(a, lam, response, n=4000, width=10.0, b=4.0e4):
    x = np.linspace(0, width, n); I = np.cos(math.pi * x * a / lam) ** 2
    counts = rng.poisson(response(b * I))
    # count dark bins: local minima of a smoothed record below 2% of its maximum, at least lam/(2a) apart
    s = np.convolve(counts, np.ones(9) / 9, mode="same"); thr = 0.02 * s.max(); z = []
    for i in range(5, n - 5):
        if s[i] <= s[i - 1] and s[i] <= s[i + 1] and s[i] < thr and (not z or x[i] - z[-1] > 0.3 * lam / a): z.append(x[i])
    sp = float(np.mean(np.diff(z))) if len(z) > 1 else float("nan")
    return dict(zeros=len(z), spacing=sp, scale_over_lam=float(1 / sp) if sp == sp else None)
lam = 1.0
lin = lambda gg: (lambda m: gg * m)
dead = lambda tau: (lambda m: m / (1 + m * tau))                   # non-paralysable dead time
out["3_internal_length"] = dict(
    X_common_gain=zeros_found(r, lam, lin(g)),
    Y_gain_pattern_does_not_reach_zero_positions=zeros_found(1.0, lam, lin(g * r * r)),
    X_with_strong_dead_time=zeros_found(r, lam, dead(1 / 2.0e4)),
    global_rescaling_a_and_lambda_by_r=zeros_found(r, lam * r, lin(g)),
    reading="zero spacing gives lam/a: X reads 1/r of Y's spacing whatever the gain, and a strong dead time leaves the zeros in place; scaling a and lam together leaves the record unchanged (the declared no-go)")
# normalized pair correlation: linear loss leaves g2 unchanged, dead time does not
def g2(mean, response, trials=200000):
    m1 = rng.exponential(mean, trials)                                 # thermal-like intensity fluctuations
    c = response(m1); n1 = rng.poisson(c); n2 = rng.poisson(c)
    return float(np.mean(n1 * n2) / (np.mean(n1) * np.mean(n2)))
out["3b_pair_correlation"] = dict(linear_gain_1=g2(50, lin(1.0)), linear_gain_0p5=g2(50, lin(0.5)), dead_time=g2(50, dead(1 / 30.0)),
    reading="g2 stays near 2 under any linear gain; dead time pulls it down, so a correlation-width channel needs a dead-time witness")
print(json.dumps(out, indent=1, default=float))
