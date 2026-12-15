"""Agent B: does smearing the layer kernel (Benincasa-Dowker nonlocality scale e) restore coherence between nearby geometries?
Phase at fixed N: c * e^(3/2) * sum_n N_n f(n,e), with
f(n,e) = (1-e)^n [1 - 9en/(1-e) + 8e^2 n(n-1)/(1-e)^2 - (4/3) e^3 n(n-1)(n-2)/(1-e)^3];  e = 1 gives the bare stencil W.
Same weak gravitational wave as paired173_b.py, shared sprinkling, N = 256."""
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

def counts(P, eps, k=2 * math.pi):
    d = P[:, None, :] - P[None, :, :]
    mid = 0.5 * (P[:, None, :] + P[None, :, :])
    h = eps * np.cos(k * (mid[..., 0] - mid[..., 3]))
    s2 = d[..., 0]**2 - (1 + h) * d[..., 1]**2 - (1 - h) * d[..., 2]**2 - d[..., 3]**2
    R = (d[..., 0] > 0) & (s2 > 0)
    Rf = R.astype(float)
    return np.bincount((Rf @ Rf)[R].astype(int), minlength=len(P))

def phase(Nn, e):
    n = np.arange(len(Nn), dtype=float)
    if e == 1.0:
        f = np.zeros_like(n); f[:4] = [1, -9, 16, -8]
    else:
        r = e / (1 - e)
        f = (1 - e)**n * (1 - 9 * r * n + 8 * r**2 * n * (n - 1) - 4 / 3 * r**3 * n * (n - 1) * (n - 2))
    return c * e**1.5 * (Nn * f).sum()

n, pairs = 256, 128
data = []
for _ in range(pairs):
    P = sprinkle(n)
    data.append((counts(P, 0.0), counts(P, 0.01), counts(sprinkle(n), 0.0)))
for e in (1.0, 0.5, 0.2, 0.1, 0.05):
    dp = np.array([phase(a, e) - phase(b, e) for b, a, _ in data])
    ind = np.array([phase(z, e) - phase(b, e) for b, _, z in data])
    print(f"e={e}: paired std {dp.std(ddof=1):7.2f} rad |<exp>| {abs(np.exp(1j*dp).mean()):.3f} | independent std {ind.std(ddof=1):7.2f} rad |<exp>| {abs(np.exp(1j*ind).mean()):.3f}")
