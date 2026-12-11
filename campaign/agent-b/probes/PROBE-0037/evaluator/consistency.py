"""PROBE-0037 · the exact finite-count consistency test (Agent A's conditional test, issue 185 comment 7628980306; issue 187).
Under the shared-gain, homogeneous-gate law each gate's three counts are independent Poisson with means g * b_j * a^j
(j = 0, 1, 2 for Z, L, V).  Conditional on N = n_Z + n_L + n_V and S = n_L + 2 n_V the law of n_V has weights
proportional to b_V^n_V b_L^n_L b_Z^n_Z / (n_V! n_L! n_Z!), free of the gain g and the scale a.
Two-sided p-value: the probability, under those weights, of a split no more probable than the observed one.
The weights are unimodal in n_V (their ratio is monotone), so the sum is taken outward from the mode until the terms are
negligible.  If the observed log-weight lies more than 200 below the mode's, the p-value is reported as 0 (below 1e-80)."""
import math

def _logw(nv, N, S, lb):
    nl = S - 2 * nv; nz = N - S + nv
    return nv * lb[2] + nl * lb[1] + nz * lb[0] - math.lgamma(nv + 1) - math.lgamma(nl + 1) - math.lgamma(nz + 1)

def p_value(nz, nl, nv, b):
    """b = (b_Z, b_L, b_V), exposures (only their ratios matter)."""
    N = nz + nl + nv; S = nl + 2 * nv
    lo = max(0, S - N); hi = S // 2
    lb = [math.log(x) for x in b]
    # the mode: the largest n in [lo, hi] with w(n) >= w(n - 1); found by bisection on the monotone ratio
    def up(n):  # True if w(n + 1) >= w(n)
        return n < hi and _logw(n + 1, N, S, lb) >= _logw(n, N, S, lb)
    a, c = lo, hi
    while a < c:
        m = (a + c) // 2
        if up(m): a = m + 1
        else: c = m
    mode = a; lmax = _logw(mode, N, S, lb); lobs = _logw(nv, N, S, lb)
    if lobs < lmax - 200: return 0.0
    cut = min(lobs - 40, lmax - 50)
    tot = 0.0; tail = 0.0
    for step in (-1, 1):
        n = mode if step == 1 else mode - 1
        while lo <= n <= hi:
            l = _logw(n, N, S, lb)
            if l < cut: break
            w = math.exp(l - lmax); tot += w
            if l <= lobs + 1e-9: tail += w
            n += step
    return min(1.0, tail / tot)

def calibration_corners(cal_rows, k=2.0):
    """Exposure estimates from the calibration rows and the frozen uncertainty method: every corner of
    b_j * (1 +- k / sqrt(total_j)) for j = Z, L, V, plus the centre (27 points in all, each coordinate at -, 0, +)."""
    C = len(cal_rows); tot = {j: sum(r["counts"][j] for r in cal_rows) for j in "ZLV"}
    centre = {j: tot[j] / C for j in "ZLV"}; rel = {j: k / math.sqrt(tot[j]) for j in "ZLV"}
    pts = []
    for sz in (-1, 0, 1):
        for sl in (-1, 0, 1):
            for sv in (-1, 0, 1):
                pts.append((centre["Z"] * (1 + sz * rel["Z"]), centre["L"] * (1 + sl * rel["L"]), centre["V"] * (1 + sv * rel["V"])))
    return centre, pts

def gate_p(nz, nl, nv, corners):
    """Calibration-robust p-value: the largest p over the exposure corners (a gate is flagged only if every corner flags it)."""
    return max(p_value(nz, nl, nv, b) for b in corners)

def route_test(route, corners, level):
    """Bonferroni over the route's gates: flagged if the smallest gate p-value is below level / number of gates."""
    n = route["counts"]; G = len(n["V"])
    ps = [gate_p(n["Z"][g], n["L"][g], n["V"][g], corners) for g in range(G)]
    return dict(gate_p=ps, flagged=min(ps) < level / G)
