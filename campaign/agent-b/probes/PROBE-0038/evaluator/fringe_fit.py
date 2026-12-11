"""PROBE-0038 · Agent B's own fringe fitter, used by the evaluator only for the detector witness (calibration phase steps)
and for the reference-free sensitivity.  It is not the scored reader.  Centred bin coordinate j - (B - 1)/2."""
import math
import numpy as np

def _design(B, f):
    x = np.arange(B) - (B - 1) / 2; w = 2 * math.pi * f * x
    return np.column_stack([np.ones(B), np.cos(w), np.sin(w)])

def fit(counts, band):
    """carrier frequency (cycles per bin), phase (counts ~ c0 [1 + V cos(2 pi f x + phase)]) and contrast"""
    y = np.asarray(counts, dtype=float); B = len(y); x = np.arange(B) - (B - 1) / 2; r = y - y.mean()
    fs = np.linspace(band[0], band[1], int((band[1] - band[0]) * B * 32) + 1)
    P = np.abs(np.exp(-2j * math.pi * np.outer(fs, x)) @ r); k = int(np.argmax(P))
    lo, hi = fs[max(k - 1, 0)], fs[min(k + 1, len(fs) - 1)]
    def rss(f):
        X = _design(B, f); c = np.linalg.lstsq(X, y, rcond=None)[0]; return float(((y - X @ c) ** 2).sum())
    for _ in range(80):
        m1, m2 = lo + 0.381966 * (hi - lo), lo + 0.618034 * (hi - lo)
        if rss(m1) < rss(m2): hi = m2
        else: lo = m1
    f = (lo + hi) / 2; c0, cc, ss = np.linalg.lstsq(_design(B, f), y, rcond=None)[0]
    return dict(f=float(f), phase=float(math.atan2(-ss, cc)), contrast=float(math.hypot(cc, ss) / c0))

def phase_step(before, after, band):
    a, b = fit(before, band), fit(after, band); f = (a["f"] + b["f"]) / 2
    ph = []
    for y in (before, after):
        c0, cc, ss = np.linalg.lstsq(_design(len(y), f), np.asarray(y, dtype=float), rcond=None)[0]; ph.append(math.atan2(-ss, cc))
    return math.remainder(ph[1] - ph[0], 2 * math.pi)
