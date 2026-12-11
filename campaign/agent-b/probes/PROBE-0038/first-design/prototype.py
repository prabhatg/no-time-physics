#!/usr/bin/env python3
"""PROBE-0038 · first-design prototype (not frozen, not scored, no count).  Usage: python3 prototype.py out.json
Question: does a fringe-spacing channel, read against a reference arm on the same detector grid, recover the gate scale
where the T628 count channels cannot (gains (1, r, r^2)), survive a stateful detector, and fail exactly where a matched
change of scale with wavelength or with pitch, applied also to the reference arm, preserves the record?
Detector model (generator only): bins visited in a scan order (direction randomized per record) with equal dwell; photon
arrivals Poisson in each dwell; non-paralysable dead time tau carried across bins in scan order; additive background.
Reader (sees counts only): periodogram peak in a frozen band, refined by a local least-squares sinusoid fit; scale per
gate = f_gate / f_ref; refusal if fitted contrast < 0.15 or the peak sits on a band edge."""
import json, math, sys
import numpy as np
rng = np.random.default_rng(380038)
B, DWELL = 256, 1.0                        # bins per record; dwell per bin (generator units)
def record(f, phase, rate, contrast, background, tau, direction):
    """counts per bin for intensity rate * (1 + contrast cos(2 pi f j + phase)) + background, through a stateful detector"""
    lam = rate * (1 + contrast * np.cos(2 * math.pi * f * np.arange(B) + phase)) + background
    order = range(B) if direction > 0 else range(B - 1, -1, -1)
    counts = np.zeros(B, dtype=int); t_free = -1.0; t0 = 0.0
    for j in order:
        n = rng.poisson(lam[j] * DWELL); ts = np.sort(rng.uniform(t0, t0 + DWELL, n)); c = 0
        for t in ts:
            if t >= t_free: c += 1; t_free = t + tau
        counts[j] = c; t0 += DWELL
    return counts
def read(counts, band):
    """frequency in cycles per bin: periodogram peak in band, then local least-squares refinement; None on refusal"""
    y = counts - counts.mean(); j = np.arange(B)
    fs = np.linspace(band[0], band[1], 4001); P = np.abs(np.exp(-2j * math.pi * np.outer(fs, j)) @ y)
    k = int(np.argmax(P)); edge = k in (0, len(fs) - 1)
    def resid(f):
        X = np.column_stack([np.ones(B), np.cos(2 * math.pi * f * j), np.sin(2 * math.pi * f * j)]); c = np.linalg.lstsq(X, counts, rcond=None)[0]
        return float(((counts - X @ c) ** 2).sum()), c
    lo, hi = fs[max(k - 2, 0)], fs[min(k + 2, len(fs) - 1)]
    for _ in range(60):                      # golden-section on the residual
        m1, m2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
        if resid(m1)[0] < resid(m2)[0]: hi = m2
        else: lo = m1
    f = (lo + hi) / 2; c = resid(f)[1]; contrast = math.hypot(c[1], c[2]) / c[0]
    return None if edge or contrast < 0.15 else dict(f=f, contrast=contrast)
q, lam_ = 0.2, 2.0                          # pitch and wavelength in reference-coordinate units: f = a q / lam
band = (0.05, 0.25)                         # frozen from the reference arm's independent calibration (a = 1 gives 0.1)
det = dict(rate=400.0, contrast=0.8, background=40.0, tau=0.0008)
def gate_scale(a, lam=lam_, pitch=q, ref_lam=lam_, ref_pitch=q, ref_a=1.0, **kw):
    d = dict(det, **kw)
    g = read(record(a * pitch / lam, rng.uniform(0, 2 * math.pi), d["rate"], d["contrast"], d["background"], d["tau"], rng.choice([-1, 1])), band)
    r = read(record(ref_a * ref_pitch / ref_lam, rng.uniform(0, 2 * math.pi), d["rate"], d["contrast"], d["background"], d["tau"], rng.choice([-1, 1])), band)
    return None if g is None or r is None else g["f"] / r["f"]
out = {}
r_ = 6 / 5
out["scale_1.2_fixed_references"] = gate_scale(r_)
out["scale_1.0_with_gain_law_counts (fringe unaffected by count gains)"] = gate_scale(1.0)
out["scale_1.2_strong_dead_time_tau_0.002"] = gate_scale(r_, tau=0.002)
out["scale_1.2_background_equal_to_signal"] = gate_scale(r_, background=400.0)
out["scale_1.2_low_contrast_0.05 (expect refusal)"] = gate_scale(r_, contrast=0.05)
out["wavelength_drift_1.2_seen_by_reference (a = 1.2 reads 1.2)"] = gate_scale(r_, lam=lam_ * r_, ref_lam=lam_ * r_)
out["COLLISION scale and wavelength x1.2, reference arm length x1.2 too (reads 1.0, truth 1.2)"] = gate_scale(r_, lam=lam_ * r_, ref_lam=lam_ * r_, ref_a=r_)
out["pitch x1/1.2 on the shared grid, scale x1.2: the same-grid reference cancels the pitch (reads 1.2)"] = gate_scale(r_, pitch=q / r_, ref_pitch=q / r_)
def absolute_reader(a, pitch, lam=lam_, **kw):
    """a reader without a reference arm: scale = f * nominal wavelength / nominal pitch"""
    d = dict(det, **kw); g = read(record(a * pitch / lam, rng.uniform(0, 2 * math.pi), d["rate"], d["contrast"], d["background"], d["tau"], rng.choice([-1, 1])), band)
    return None if g is None else g["f"] * lam_ / q
out["COLLISION without a reference arm: scale x1.2 and pitch x1/1.2 (reads 1.0, truth 1.2)"] = absolute_reader(r_, q / r_)
out["COLLISION without a reference arm: scale x1.2 and wavelength x1.2 (reads 1.0, truth 1.2)"] = absolute_reader(r_, q, lam=lam_ * r_)
out["count gains g(1, r, r^2) at g = 0.6"] = [0.6, 0.6 * r_, 0.6 * r_ * r_]
reps = [gate_scale(r_) for _ in range(20)]
out["scale_1.2_20_repeats_mean_sd"] = [float(np.mean(reps)), float(np.std(reps, ddof=1))]
json.dump(out, open(sys.argv[1], "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
