"""PROBE-0025 readers: decoders, reading cells and exact binomial bounds.  Standard library only.

A reader holds, per unit, LAW-0039's public record (final tooth labels i and j, fuel remaining, waste) and the three
final register labels c, e, f.  Spent fuel of B is 25 minus its remaining fuel: one token per request, a local record
of attempts, with no order or index in it."""
import math

FUEL_A, FUEL_B = 17, 25
CRT3 = {(t % 6, t % 7, t % 5): t for t in range(210)}
CRTF = {(t % 6, t % 11): t for t in range(66)}
CRT35 = {(t % 7, t % 5): t for t in range(35)}


def decode(j, fuel_b, c, e, f):
    """Returns (t, rr, v, v25, vf): the decoded advances and refusals and the three instruments' calls (None when a
    decoder is inconclusive)."""
    nb = FUEL_B - fuel_b
    t = CRT3[(j, c, e)]
    rr = CRTF[((nb - j) % 6, f)]
    v = t if t <= nb else None
    v25 = t if t <= FUEL_B else None
    vf = t if (t <= nb and rr <= nb and t + rr == nb) else None
    return t, rr, v, v25, vf


def cell(t, nb):
    """Reading cell of a decoded count: whole turns of B by whole sixes of apparent refusals."""
    return "%d,%d" % (min(t // 6, 3), min((nb - t) // 6, 3))


def cell25(t):
    return "%d" % min(t // 6, 3)


def _log_pmf(k, n, p):
    if p <= 0.0:
        return 0.0 if k == 0 else -math.inf
    if p >= 1.0:
        return 0.0 if k == n else -math.inf
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log1p(-p)


def binom_cdf(w, n, p):
    if w >= n:
        return 1.0
    return min(1.0, sum(math.exp(_log_pmf(k, n, p)) for k in range(w + 1)))


def cp_upper(w, n, confidence):
    """One-sided Clopper-Pearson upper bound on a proportion after w events in n trials."""
    if n == 0 or w >= n:
        return 1.0
    alpha = 1.0 - confidence
    lo, hi = w / n, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if binom_cdf(w, n, mid) > alpha:
            lo = mid
        else:
            hi = mid
    return hi


def binom_limit(n, p, alpha):
    """Smallest L with P(X <= L) >= 1 - alpha for X binomial(n, p)."""
    acc = 0.0
    for k in range(n + 1):
        acc += math.exp(_log_pmf(k, n, p))
        if acc >= 1.0 - alpha:
            return k
    return n


def homogeneity(counts_a, counts_b, z=3.0902):
    """Pearson chi-square for 'two samples share one distribution over categories', with the Wilson-Hilferty 99.9% limit.
    Used as a population gate: do the held readings fall over the reading cells as the commissioning readings did?"""
    keys = sorted(k for k in set(counts_a) | set(counts_b) if counts_a.get(k, 0) + counts_b.get(k, 0) > 0)
    na = sum(counts_a.get(k, 0) for k in keys); nb = sum(counts_b.get(k, 0) for k in keys)
    if na == 0 or nb == 0 or len(keys) < 2:
        return {"chi_square": None, "degrees_of_freedom": 0, "limit": None, "fires": False}
    chi = 0.0
    for k in keys:
        a, b = counts_a.get(k, 0), counts_b.get(k, 0)
        ea = (a + b) * na / (na + nb); eb = (a + b) * nb / (na + nb)
        chi += (a - ea) ** 2 / ea + (b - eb) ** 2 / eb
    df = len(keys) - 1
    limit = df * (1 - 2 / (9 * df) + z * math.sqrt(2 / (9 * df))) ** 3
    return {"chi_square": round(chi, 6), "degrees_of_freedom": df, "limit": round(limit, 6), "fires": chi > limit}
