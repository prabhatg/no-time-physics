"""Agent B independent checks for LAW-0168 (PR #367).

Written from the equations stated in mechanism.md, jps/README.md and
order/README.md, without importing A's code. Needs numpy and sympy only.
"""
import math
import numpy as np
import sympy as s

print("== 1. Null junction at a luminal wall ==")
rho, D, u, r = s.symbols('rho Delta u r', positive=True)
g2 = 1 / (1 - u**2)
E = (4 * g2 - 1) * r / 3
F = 4 * r * g2 * u / 3
P = r / 3 + u * F
# flux through z - t = 0 with n = (-1,0,0,1): -T^{t nu} + T^{z nu} continuous
# upstream: radiation at rest rho plus vacuum L+, downstream fluid plus vacuum L- = L+ - Delta
sol = s.solve([s.Eq(E - F, rho + D), s.Eq(F - P, D - rho / 3)], [r, u], dict=True)
sol = [x for x in sol if x[u].is_positive is not False]
print("solutions:", sol)
assert len(sol) == 1
rs, us = sol[0][r], sol[0][u]
assert s.simplify(rs - (rho + 3 * D)) == 0
assert s.simplify(us - 3 * D / (2 * rho + 3 * D)) == 0
Elab = s.simplify(E.subs({r: rs, u: us}) / rho)
d = s.symbols('d', positive=True)
assert s.simplify(Elab.subs(D, d * rho) - (1 + 3 * d + 3 * d**2)) == 0
ent = s.simplify(((rs / rho)**s.Rational(3, 4) * s.sqrt(g2) * (1 - u)).subs(u, us).subs(D, d * rho))
assert s.simplify(ent**4 - (1 + 3 * d)) == 0
print("r = rho+3Delta, u = 3d/(2+3d), E/rho = 1+3d+3d^2, entropy flux ratio^4 = 1+3d: OK")
for dv, name in [(1.70876, 'medium N=4096'), (0.345371, 'N=2,026,546'), (0.00170876, 'smallest b, N=4096')]:
    print(f"  {name}: d={dv}, u={3*dv/(2+3*dv):.6f}")

print("\n== 2. Drag pressure from reflection ==")
v, mu = s.symbols('v mu', positive=True)
drag = (1 - v**2)**2 * s.integrate(mu**2 * ((1 - v * mu)**-4 - (1 + v * mu)**-4), (mu, 0, 1))
assert s.simplify(drag - 2 * v * (3 + v**2) / (3 * (1 - v**2))) == 0
print("P = 2 R rho v (3+v^2) / (3 (1-v^2)): OK")
# terminal Lorentz factor when P = Delta, large gamma: P ~ (8/3) R rho gamma^2
Rr = 1e-18
for dv in (1.70876, 0.00170876):
    # large gamma: P -> (8/3) R rho gamma^2, so P = Delta gives gamma^2 = 3d/(8R)
    print(f"  d={dv}: terminal gamma ~ {math.sqrt(3*dv/(8*Rr)):.4e} (A's wall.log: 8.00e8 and 2.53e7)")

print("\n== 3. Receiving-sector precursor and thermalization (B estimate) ==")
T0 = 1.03188e-4  # eV, A's unheated bath temperature today, g*=1
for dv, gam in [(1.70876, 8.00492e8), (0.00170876, 2.53138e7)]:
    amp = 4 * gam**2  # lab energy gain of a head-on reflected massless quantum, (1+v)/(1-v)
    Ehard = amp * 2.701 * T0  # mean thermal energy of a massless boson is 2.701 T
    frac = Rr * amp  # fraction of bath energy flux carried off, order d
    s_mand = 2 * Ehard * 2.701 * T0
    n = 1.2020569 / math.pi**2 * T0**3
    Hev = 2.2e-18 * 6.582119569e-16
    # lambda chi^4/4! 2->2, sigma ~ lambda^2/(32 pi s); Gamma/H = 1 sets lambda_min
    lam_min = math.sqrt(Hev * 32 * math.pi * s_mand / n)
    print(f"  d={dv}: gamma={gam:.3e}, reflected quantum gain {amp:.3e}, hard energy ~ {Ehard:.3e} eV,"
          f" energy share R*4gamma^2={frac:.3f}, lambda_chi for one 2->2 hit per Hubble time ~ {lam_min:.1e}")
print("  Reflected quanta outrun a subluminal wall, so the heat first appears as a forward beam ahead of it.")
print("  A's junction is the downstream state of wall+beam only after the beam relaxes in a thin sheath.")

print("\n== 4. Vacuum-plus-radiation equation of state and pressure jump ==")
L, R = s.symbols('L R', positive=True)
J = L + R
w = (-L + R / 3) / J
assert s.simplify(3 * J * (1 + w) - 4 * R) == 0
print("3J(1+w) = 4R >= 0: OK, so no crossing of -1 for any positive receiver density")
dP = D + D / 3  # vacuum pressure rises by Delta, radiation pressure by Delta/3 at zero density jump
assert s.simplify(dP - 4 * D / 3) == 0
print("pressure jump at zero density jump = 4Delta/3: OK")

print("\n== 5. Collapse-model heating numbers ==")
hbar, c, m0, rC = 1.054571817e-34, 299792458.0, 1.66054e-27, 1e-7
eV = 1.602176634e-19
k = 3 * hbar**2 / (4 * m0**2 * c**2)
xi95 = k * 0.0037
xi_hist = 4.3e-31
print(f"  xi at 95% XENONnT bound = {xi95:.5e} s^-1 (A: 1.2453e-34)")
print(f"  historical/95% = {xi_hist/xi95:.4f} (A: 3452.97)")
print(f"  heating at cap = {xi95*c*c:.4e} W/kg (A: 1.119e-17)")
eps = 3 * hbar**2 / (4 * m0 * rC**2) / eV
print(f"  kick energy eps = {eps:.5e} eV (A: 3.1351e-9)")
# H* I3 = int_1^{yh} y^2 / E(y) dy with E^2 = .3y^3 + 9e-5 y^4 + .69991
yh = 7e11
t = np.linspace(0.0, math.log(yh), 2_000_001)
y = np.exp(t)
Ey = np.sqrt(0.3 * y**3 + 9e-5 * y**4 + 0.69991)
f = y**3 / Ey
I3 = float(np.sum((f[1:] + f[:-1]) * np.diff(t)) / 2)
Hs = 2.2e-18
dDQ = -xi_hist / Hs * 0.05 * I3
print(f"  H*I3 = {I3:.6e}; Delta D_Q (historical) = {dDQ:.4f} (A: -0.721); cap: {-xi95/Hs*0.05*I3:.4e} (A: -0.0002088)")
Hev = Hs * 6.582119569e-16
print(f"  thinning per reduced-Planck four-volume (H/M)^4 = {(Hev/2.435e27)**4:.5e} (A: 1.25071e-241)")

print("\n== 6. Same order, different distance: how many counts tell them apart ==")
x = np.linspace(0.0, 1.0, 400_001)
a0 = 1 / (1 + x)
a1 = a0 + x**2 * (1 - x) * (x - 0.6) / 8
trap = lambda g: float(np.sum((g[1:] + g[:-1]) * np.diff(x)) / 2)
print(f"  duration difference int(a1-a0) = {trap(a1-a0):.2e}")
da0, da1 = np.gradient(a0, x), np.gradient(a1, x)
print(f"  H D_M at x=1: {(-x*da0/a0**2)[-1]:.4f} vs {(-x*da1/a1**2)[-1]:.4f}")
# past light-cone interior of the observer at x=0: comoving radius below lookback x
V0 = trap(a0**4 * 4 * math.pi / 3 * x**3)
V1 = trap(a1**4 * 4 * math.pi / 3 * x**3)
delta = abs(V1 - V0) / V0
print(f"  four-volume of the past cone to z=1: {V0:.6f} vs {V1:.6f} (relative {delta:.3e})")
print(f"  Poisson counts needed for a 3 sigma split: N > 9/delta^2 = {9/delta**2:.3e}")
print("  With one element per Planck four-volume the cone holds ~1e240 elements, so number decides at once.")
print("  The ambiguity is order without number, the causal-set 'order + number = geometry' statement.")

print("\n== 7. Chain clock in sprinkled 4D diamonds (B's own sprinkler) ==")


def sprinkle(n, rng):
    pts = []
    while len(pts) < n:
        q = rng.uniform([0, -0.5, -0.5, -0.5], [1, 0.5, 0.5, 0.5], size=(4 * n, 4))
        rr = np.linalg.norm(q[:, 1:], axis=1)
        ok = rr < np.minimum(q[:, 0], 1 - q[:, 0])
        pts.extend(q[ok])
    return np.array(pts[:n])


def longest_from_bottom(pts, top):
    # elements inside the interval from (0,0) to top, longest chain counted in links
    t, X = pts[:, 0], pts[:, 1:]
    inside = (np.linalg.norm(X, axis=1) < t) & (np.linalg.norm(X - top[1:], axis=1) < top[0] - t)
    q = pts[inside]
    q = q[np.argsort(q[:, 0])]
    m = len(q)
    Lc = np.ones(m, dtype=int)
    for j in range(m):
        dt = q[j, 0] - q[:j, 0]
        dx = np.linalg.norm(q[:j, 1:] - q[j, 1:], axis=1)
        prec = dx < dt
        if prec.any():
            Lc[j] = 1 + Lc[:j][prec].max()
    return (Lc.max() if m else 0) + 1


rng = np.random.default_rng(20261214)
for N in (512, 2048, 8192):
    hits, ratios = 0, []
    trials = 24
    for _ in range(trials):
        n = rng.poisson(N)
        pts = sprinkle(n, rng)
        full = longest_from_bottom(pts, np.array([1.0, 0, 0, 0]))
        ok = True
        for tau in (0.35, 0.6):
            est = longest_from_bottom(pts, np.array([tau, 0, 0, 0])) / full
            ratios.append(est / tau)
            ok &= abs(est / tau - 1) <= 0.25
        hits += ok
    ratios = np.array(ratios)
    print(f"  N~{N}: both probes within 25% on {hits}/{trials}; mean est/true {ratios.mean():.3f},"
          f" min {ratios.min():.3f}, max {ratios.max():.3f}")
print("  The ratio of chains converges only as the sub-interval count grows; small probes read short.")
