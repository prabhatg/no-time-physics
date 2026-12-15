"""Agent B independent check of LAW-0174's common-count ruler (written without A's code).
Diamond of height T (tips at t = -T/2, +T/2), unit density in 3+1. Two marks at t = 0, separated by d on the x axis
(and an orthogonal pair on the y axis). C counts sprinkled points in the common future or common past of both marks.
Claims checked: F(a) = (1-a)^4 (1+2a)/8 with a = d/T; single-arm RMS near 7.9% at T = 10, d = 4 (n ~ 1309);
shared-event overlap f12 = .022498; nominal SD of the log ratio 10.15% (independent) vs 4.92% (shared)."""
import math
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(1744)
T, d = 10.0, 4.0
a0 = d / T
F = lambda a: (1 - a)**4 * (1 + 2 * a) / 8
Fp = lambda a: (1 - a)**3 * (-2 - 10 * a) / 8

def sprinkle(n):
    pts = []
    while len(pts) < n:
        q = rng.uniform(-T / 2, T / 2, size=(8 * n, 4))
        ok = np.linalg.norm(q[:, 1:], axis=1) < T / 2 - np.abs(q[:, 0])
        pts.extend(q[ok].tolist())
    return np.array(pts[:n])

def common(P, m1, m2):
    def fut(m):
        dt = P[:, 0] - m[0]; dx = np.linalg.norm(P[:, 1:] - m[1:], axis=1)
        return dt > dx, -dt > dx
    f1, p1 = fut(m1); f2, p2 = fut(m2)
    return (f1 & f2) | (p1 & p2)

mx = (np.array([0, -d / 2, 0, 0]), np.array([0, d / 2, 0, 0]))
my = (np.array([0, 0, -d / 2, 0]), np.array([0, 0, d / 2, 0]))
nmean = math.pi / 24 * T**4
# 1. volume fraction and overlap by direct Monte Carlo
P = sprinkle(2_000_000)
cx = common(P, *mx); cy = common(P, *my)
print(f"1  F({a0}) formula {F(a0):.6f}  MC {cx.mean():.6f}+-{math.sqrt(cx.mean()*(1-cx.mean())/len(P)):.6f};  f12 MC {(cx & cy).mean():.6f} (A: .022498382)")
for a in (0.1, 0.25, 0.6):
    m1 = np.array([0, -a * T / 2, 0, 0]); m2 = np.array([0, a * T / 2, 0, 0])
    print(f"1  F({a}) formula {F(a):.6f}  MC {common(P[:500000], m1, m2).mean():.6f}")
# 2. estimator on sprinklings
est, logr = [], []
for _ in range(4000):
    n = rng.poisson(nmean)
    Q = sprinkle(n)
    fx = common(Q, *mx).mean(); fy = common(Q, *my).mean()
    Th = (24 * n / math.pi)**0.25
    ax = brentq(lambda a: F(a) - fx, 0, 1); ay = brentq(lambda a: F(a) - fy, 0, 1)
    est.append(Th * ax); logr.append(math.log(ax / ay))
est = np.array(est); logr = np.array(logr)
print(f"2  single arm: mean d-hat {est.mean():.4f}, RMS error {math.sqrt(((est-d)**2).mean())/d*100:.2f}% (delta method {math.sqrt(F(a0)*(1-F(a0))/nmean)/abs(Fp(a0))/a0*100:.2f}%)")
print(f"2  log ratio x/y with shared events: SD {logr.std()*100:.2f}% (A: 4.92%)")
# independent arms: separate sprinklings
li = []
for _ in range(4000):
    Q1 = sprinkle(rng.poisson(nmean)); Q2 = sprinkle(rng.poisson(nmean))
    ax = brentq(lambda a: F(a) - common(Q1, *mx).mean(), 0, 1); ay = brentq(lambda a: F(a) - common(Q2, *my).mean(), 0, 1)
    li.append(math.log(ax / ay))
print(f"2  log ratio with independent arms: SD {np.std(li)*100:.2f}% (A: 10.15%)")
