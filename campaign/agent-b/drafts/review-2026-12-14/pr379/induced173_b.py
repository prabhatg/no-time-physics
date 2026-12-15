"""Agent B independent checks of LAW-0173 (PR #379), written without A's code.
1. Heat-kernel normalization: one mode per component per 4-volume l^4 gives M^2 l^2 = W/(24 pi).
2. Standard Model count W = sum(1-6xi) + N_Weyl - 4 N_gauge; fractions of target.
3. B's new point: the Higgs curvature coupling that makes the SM induce the observed coefficient.
4. Same-noise counterexample arithmetic (families A and B).
5. Dephasing of exp(i c W) over random sprinklings of a unit 4D diamond at fixed N (independent sprinkler).
6. Unimodular reading of the missing c*N term: size of Sorkin's fluctuating Lambda."""
import math
import numpy as np
import sympy as sp

# 1. normalization
eps, p, l, W, M2 = sp.symbols('epsilon p ell W M2', positive=True)
modes = sp.integrate(2 * sp.pi**2 * p**3 * sp.exp(-eps * p**2), (p, 0, sp.oo)) / (2 * sp.pi)**4   # int d^4p/(2pi)^4
eps_l = sp.solve(sp.Eq(modes, 1 / l**4), eps)[0]
# Euclidean one-loop: Gamma = -1/2 int ds/s Tr e^{-s P}; R-term of heat kernel (4 pi s)^-2 * s * (W/6) R per unit weight
s = sp.symbols('s', positive=True)
coefR = -sp.Rational(1, 2) * sp.integrate(1 / s * (4 * sp.pi * s)**-2 * s * W / 6, (s, eps, sp.oo))   # coefficient of R in Gamma
M2val = sp.simplify(-2 * coefR.subs(eps, eps_l))          # Gamma contains -M^2/2 R
print("1  eps =", eps_l, "  M^2 l^2 =", sp.simplify(M2val * l**2), "  target W =", sp.nsimplify(24 * sp.pi), "=", float(24 * sp.pi))

# 2. Standard Model
target = 24 * math.pi
def Wf(scal, weyl, gauge, xi=0.0):
    return scal * (1 - 6 * xi) + weyl - 4 * gauge
for name, w in [("minimal SM", Wf(4, 45, 12)), ("SM + 3 sterile Weyl", Wf(4, 48, 12)),
                ("SM counting 2 polarizations per gauge field (+3 sterile)", 4 + 48 + 2 * 12),
                ("conformal Higgs (xi=1/6)", Wf(4, 45, 12, 1 / 6))]:
    print(f"2  {name}: W = {w:g}, fraction of target = {w / target:.6f}")
print(f"2  gauge contact shift vs polarization count: {-4*12 - 2*12}")

# 3. Higgs curvature coupling needed (convention: L contains -xi R phi^2 / 2, conformal xi = 1/6)
for name, rest in [("minimal SM", 45 - 48), ("SM + 3 sterile", 48 - 48)]:
    xi = (1 - (target - rest) / 4) / 6
    print(f"3  {name}: Higgs xi needed = {xi:.4f}  (4(1-6xi) = {4*(1-6*xi):.4f})")
mH = 125.25; hbarc = 1.9733e-16  # GeV m
print(f"3  any xi-mediated Higgs force has range 1/m_H = {hbarc/mH:.2e} m; shift of Planck mass xi v^2/M^2 = {3.1*246.22**2/(2.435e18)**2:.1e}")

# 4. Same-noise counterexample
fam = {"A": [1, 0], "B": [sp.Rational(4, 5), sp.Rational(3, 5)]}
for k, w in fam.items():
    print(f"4  family {k}: N={len(w)}, P1={sum(w)}, P2={sum(x**2 for x in w)}")
print("4  inverse-G ratio B/A =", sum(fam['B']) / sum(fam['A']))

# 5. dephasing
c = 4 / math.sqrt(6)
rng = np.random.default_rng(27182818)
def sprinkle(n):
    pts = []
    while len(pts) < n:
        q = rng.uniform(-1, 1, size=(8 * n, 4))
        ok = np.linalg.norm(q[:, 1:], axis=1) < 1 - np.abs(q[:, 0])
        pts.extend(q[ok].tolist())
    return np.array(pts[:n])
for n in (16, 64, 256):
    ph = []
    for _ in range(256):
        P = sprinkle(n)
        dt = P[:, None, 0] - P[None, :, 0]
        dx2 = ((P[:, None, 1:] - P[None, :, 1:]) ** 2).sum(-1)
        R = (dt > 0) & (dt * dt > dx2)
        Rf = R.astype(float)
        inner = (Rf @ Rf)[R].astype(int)          # interior count of each related pair
        Nn = np.bincount(inner, minlength=4)[:4]
        Wv = Nn[0] - 9 * Nn[1] + 16 * Nn[2] - 8 * Nn[3]
        ph.append(c * Wv)
    ph = np.array(ph)
    print(f"5  N={n}: std of c*W = {ph.std(ddof=1):.1f} rad, |mean exp(i c W)| = {abs(np.exp(1j*ph).mean()):.3f} (noise 1/16 = .0625)")

# 6. unimodular reading
lp = 1.616e-35; H0 = 2.2e-18; cl = 2.998e8
V4 = (cl / H0)**4          # Hubble 4-volume, rough
Nh = V4 / lp**4
print(f"6  Hubble 4-volume in Planck units N ~ {Nh:.1e}; Lambda l_p^2 ~ N^-1/2 = {Nh**-0.5:.1e}; observed Lambda l_p^2 ~ {1.1e-52*lp**2:.1e}")
