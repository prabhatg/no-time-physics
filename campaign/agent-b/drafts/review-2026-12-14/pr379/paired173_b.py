"""Agent B: A's request in PR #379 - compare the vacuum phase c*W on paired weak-metric histories that share a sprinkling
with independent histories. Weak plus-polarized gravitational wave h_xx = -h_yy = eps*cos(k(t - z)) in a unit 4D diamond,
causal relation from the metric at the pair midpoint (adequate for weak, smooth waves). Fixed count N."""
import math
import numpy as np
c = 4 / math.sqrt(6)
rng = np.random.default_rng(31415)

def sprinkle(n):
    pts = []
    while len(pts) < n:
        q = rng.uniform(-1, 1, size=(8 * n, 4))
        ok = np.linalg.norm(q[:, 1:], axis=1) < 1 - np.abs(q[:, 0])
        pts.extend(q[ok].tolist())
    return np.array(pts[:n])

def W_of(P, eps, k):
    d = P[:, None, :] - P[None, :, :]
    mid = 0.5 * (P[:, None, :] + P[None, :, :])
    h = eps * np.cos(k * (mid[..., 0] - mid[..., 3]))
    s2 = d[..., 0]**2 - (1 + h) * d[..., 1]**2 - (1 - h) * d[..., 2]**2 - d[..., 3]**2
    R = (d[..., 0] > 0) & (s2 > 0)
    Rf = R.astype(float)
    inner = (Rf @ Rf)[R].astype(int)
    Nn = np.bincount(inner, minlength=4)[:4]
    return Nn[0] - 9 * Nn[1] + 16 * Nn[2] - 8 * Nn[3], R

n, pairs, k = 256, 128, 2 * math.pi
for eps in (0.001, 0.01, 0.05):
    dphi, flips, indep = [], [], []
    for _ in range(pairs):
        P = sprinkle(n)
        W0, R0 = W_of(P, 0.0, k)
        W1, R1 = W_of(P, eps, k)
        dphi.append(c * (W1 - W0)); flips.append((R0 != R1).sum())
        W2, _ = W_of(sprinkle(n), eps, k)
        indep.append(c * (W2 - W0))
    dphi = np.array(dphi); indep = np.array(indep)
    print(f"eps={eps}: flipped relations mean {np.mean(flips):.1f} of ~{n*(n-1)//4} | paired: std c*dW {dphi.std(ddof=1):.2f} rad, "
          f"|<exp(i c dW)>| {abs(np.exp(1j*dphi).mean()):.3f}, mean c*dW {dphi.mean():.2f} | independent: std {indep.std(ddof=1):.1f} rad, "
          f"|<exp>| {abs(np.exp(1j*indep).mean()):.3f}")
