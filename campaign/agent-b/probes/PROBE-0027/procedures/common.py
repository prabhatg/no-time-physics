"""PROBE-0027 · shared arithmetic of the two forecasting procedures.  Standard library only.
Nothing in this file reads a record; energy_only.py and count_only.py each read only their own inputs."""
import json, math, pathlib

DESIGN = json.load(open(pathlib.Path(__file__).resolve().parents[1] / "design.json"))
_g = DESIGN["grid"]
GRID = [10 ** (_g["log10_min"] + (_g["log10_max"] - _g["log10_min"]) * i / _g["steps"]) for i in range(_g["steps"] + 1)]


def kin(m, k1, n):
    """Kinetic energy at n quanta, and the energy per quantum q, on the hyperbolic family with rest energy m and first
    rung k1.  The family has the quadratic law as its limit m -> infinity and the linear law as m -> 0."""
    n = abs(n); q2 = k1 * k1 + 2 * m * k1
    return math.sqrt(m * m + q2 * n * n) - m, math.sqrt(q2)


def chi_at(Kp, se, m):
    """Best first rung at fixed rest energy, by golden section, and its chi-square against the three rungs."""
    lo, hi = 1e-5, 3.0
    f = lambda k1: sum(((kin(m, k1, n)[0] - Kp[n]) / se[n]) ** 2 for n in (1, 2, 3))
    for _ in range(70):
        x1, x2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
        if f(x1) < f(x2): hi = x2
        else: lo = x1
    k1 = (lo + hi) / 2
    return f(k1), k1


def profile(Kp, se):
    """Profile of the rest energy.  Returns the minimum chi-square, a list of (chi2, m, k1) sampled across the range
    where chi2 exceeds the minimum by at most DESIGN['chi_range'], the two ends (None when open) and the best m."""
    coarse = [(chi_at(Kp, se, m)[0], m) for m in GRID]
    i = min(range(len(coarse)), key=lambda j: coarse[j][0])
    a, b = math.log(GRID[max(i - 1, 0)]), math.log(GRID[min(i + 1, len(GRID) - 1)])
    for _ in range(50):
        x1, x2 = a + 0.382 * (b - a), a + 0.618 * (b - a)
        if chi_at(Kp, se, math.exp(x1))[0] < chi_at(Kp, se, math.exp(x2))[0]: b = x2
        else: a = x1
    mb = math.exp((a + b) / 2); cmin = chi_at(Kp, se, mb)[0]

    def edge(far):
        if chi_at(Kp, se, far)[0] - cmin <= DESIGN["chi_range"]:
            return None
        u, v = math.log(mb), math.log(far)
        for _ in range(60):
            mid = (u + v) / 2
            if chi_at(Kp, se, math.exp(mid))[0] - cmin <= DESIGN["chi_range"]: u = mid
            else: v = mid
        return math.exp(u)
    lo, hi = edge(GRID[0]), edge(GRID[-1])
    ends = (lo if lo else 1e-7, hi if hi else 1e10)
    ms = [math.exp(math.log(ends[0]) + (math.log(ends[1]) - math.log(ends[0])) * j / 40) for j in range(41)] + [mb]
    return cmin, sorted(((chi_at(Kp, se, m)[0], m, chi_at(Kp, se, m)[1]) for m in ms), key=lambda p: p[1]), lo, hi, mb


def ledger_ratio(m, k1, n):
    """D = (E + cP)/m at n quanta."""
    k, q = kin(m, k1, n)
    return (m + k + q * abs(n)) / m


def fit(pairs):
    """Least-squares line through (identifier, stamp) pairs.  Stamps are floors at 1/sub of a tick, so half a
    subdivision is added to the intercept."""
    n = len(pairs); mx = sum(p[0] for p in pairs) / n; my = sum(p[1] for p in pairs) / n
    b = sum((p[0] - mx) * (p[1] - my) for p in pairs) / sum((p[0] - mx) ** 2 for p in pairs)
    return my - b * mx + 0.5 / DESIGN["sub"], b
