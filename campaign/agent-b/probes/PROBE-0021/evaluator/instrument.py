"""Agent B · PROBE-0001 · public estimators for the phase-sensitive marker instrument.

Everything here maps raw issued counts to calibrated quantities.  It contains no
spin dynamics beyond the SU(2) constant p = 1/(2J+1) used to turn a measured complex
no-transfer amplitude into a sector phase.  The sealed apparatus is not imported.

Order of latent cells (port, recoil): (+,0), (-,0), (+,1), (-,1); '+' bright, '-' dark.
Order of the nine recorded cells: 3*row + col with rows bright, dark, missing and
columns no_recoil, one_recoil, missing.  Every frequency is over ISSUED trials.
Angles are radians.  kappa = <u|v> = <unmarked|marked>.  A positive arm phase advances
the active arm; a positive label phase chi advances the recoiled label.
"""
import numpy as np

LATENT = ["+0", "-0", "+1", "-1"]
RECORDED = ["bright/no_recoil", "bright/one_recoil", "bright/missing", "dark/no_recoil", "dark/one_recoil",
            "dark/missing", "missing/no_recoil", "missing/one_recoil", "missing/missing"]


def response_matrix(commissioning_counts):
    """9x4 estimate of P(recorded | latent) from the truth-labelled commissioning table."""
    counts = np.asarray(commissioning_counts, dtype=float)  # (4 truth cells, 9 recorded)
    return (counts / counts.sum(axis=1, keepdims=True)).T


def unfold(counts9, response, iterations=3):
    """Response-corrected latent probabilities on the issued denominator.

    Iteratively reweighted least squares, weights 1/max(fitted, 0.5/N), started from
    ordinary least squares.  No positivity or normalisation constraint is imposed, so a
    physical zero can come out slightly negative; that value is retained."""
    counts9 = np.asarray(counts9, dtype=float)
    n = counts9.sum()
    f = counts9 / n
    pi = np.linalg.lstsq(response, f, rcond=None)[0]
    for _ in range(iterations):
        fitted = np.maximum(response @ pi, 0.5 / n)
        weighted = response / fitted[:, None]
        pi = np.linalg.solve(response.T @ weighted, weighted.T @ f)
    return pi


def marginals(pi):
    """(dark port, one recoil, dark and one recoil) from latent probabilities."""
    return np.array([pi[1] + pi[3], pi[2] + pi[3], pi[3]])


def dark_fraction(counts9, response):
    return marginals(unfold(counts9, response))[0]


def recoil_fraction(counts9, response):
    return marginals(unfold(counts9, response))[1]


def quadrature(counts_offset0, counts_plus, counts_minus, response):
    """Complex C + iS with C = 1 - 2 d(0), S = d(+pi/2) - d(-pi/2).

    For any preparation this equals 2 * block mean of exp(i arm phase) <bypass|active>/2
    summed over the preparation mixture, i.e. Re and Im of the mean interference term."""
    d0 = dark_fraction(counts_offset0, response)
    dp = dark_fraction(counts_plus, response)
    dm = dark_fraction(counts_minus, response)
    return complex(1 - 2 * d0, dp - dm)


def fringe_fit(chi, rate, scale):
    """Least squares R = O + X cos((1+scale)chi) - Y sin((1+scale)chi); returns O, X+iY, rss."""
    arg = (1 + scale) * np.asarray(chi)
    design = np.stack([np.ones_like(arg), np.cos(arg), -np.sin(arg)], axis=1)
    coef, *_ = np.linalg.lstsq(design, rate, rcond=None)
    rss = float(((design @ coef - rate) ** 2).sum())
    return coef[0], complex(coef[1], coef[2]), rss


def fringe_scale(chi, rate, lo=-0.05, hi=0.05, steps=60):
    """Scale error of the label-phase shifter from the marker-off scan (golden section)."""
    g = (np.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = fringe_fit(chi, rate, c)[2], fringe_fit(chi, rate, d)[2]
    for _ in range(steps):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = fringe_fit(chi, rate, c)[2]
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = fringe_fit(chi, rate, d)[2]
    return (a + b) / 2


def kappa_from_scans(chi, counts_on, counts_off, response):
    """Complex marker overlap from the recoil-channel fringe with the marker on and
    shuttered.  The ratio of the two complex fringe amplitudes cancels the contact
    amplitudes, the preparation weight, the shifter offset and, to first order, the
    reader efficiency."""
    rate_on = np.array([recoil_fraction(c, response) for c in counts_on])
    rate_off = np.array([recoil_fraction(c, response) for c in counts_off])
    scale = fringe_scale(chi, rate_off)
    _, z_off, _ = fringe_fit(chi, rate_off, scale)
    _, z_on, _ = fringe_fit(chi, rate_on, scale)
    return z_on / z_off, scale, abs(z_off)


def bloch(tomography_label):
    return np.array([2 * tomography_label[a][0] / tomography_label[a][1] - 1 for a in "XYZ"])


def tomographic_overlap(tomography):
    """|kappa| from separate tomography of the two pointer states, pure-state formula
    |<u|v>|^2 = (1 + r_u . r_v)/2.  This is the ORIGINAL calibration; it carries no phase."""
    ru, rv = bloch(tomography["label0"]), bloch(tomography["label1"])
    return float(np.sqrt(max(0.0, (1 + ru @ rv) / 2))), ru, rv


def sector_phase(antiparallel_quadrature, monitor_quadrature, q_antiparallel, J=1):
    """Lower-minus-upper sector phase minus pi, and the modulus that should equal one.

    antiparallel/monitor quadrature ratio = (1-q) + q a_rel with a_rel = p + (1-p) exp(i(pi+eps))."""
    p = 1.0 / (2 * J + 1)
    a_rel = (antiparallel_quadrature / monitor_quadrature - (1 - q_antiparallel)) / q_antiparallel
    z = -(a_rel - p) / (1 - p)
    return float(np.angle(z)), float(abs(z))


def resample_counts(counts, rng):
    counts = np.asarray(counts)
    flat = counts.reshape(-1, counts.shape[-1])
    out = np.stack([rng.multinomial(int(row.sum()), row / row.sum()) if row.sum() else row for row in flat])
    return out.reshape(counts.shape)
