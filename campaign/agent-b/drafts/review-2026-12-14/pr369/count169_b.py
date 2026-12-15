"""Agent B independent checks for LAW-0169 (PR #369).

Written from the formulas stated in README.md, matter.md, count.md and
wall/README.md, without importing A's code. NumPy and SymPy only.
"""
import math
import numpy as np
import sympy as s

print("== 1. Annulus swerve distribution ==")
t, y, T, M, Y = s.symbols('t y T M Y', positive=True)
L = s.integrate(s.integrate(4 * s.pi * M**4 * t**3 * s.sinh(y)**2, (t, T / 2, T)), (y, 0, Y))
assert s.simplify(L - s.Rational(15, 64) * s.pi * (M * T)**4 * (s.sinh(2 * Y) - 2 * Y)) == 0
Et = s.integrate(t**4, (t, T / 2, T)) / s.integrate(t**3, (t, T / 2, T))
assert s.simplify(Et - s.Rational(62, 75) * T) == 0
p = math.exp(-15 * math.pi / 64 * (math.sinh(1) - 1))
print(f"L(Y) = 15pi/64 (MT)^4 [sinh 2Y - 2Y]: OK; E[t] = 62T/75: OK; P(Y>.5 at MT=1) = {p:.6f} (A: .878972)")

print("\n== 2. Diffusion constant C4 and a Monte Carlo check ==")
C4 = math.gamma(5 / 3) * (16 / (5 * math.pi))**(2 / 3) * 75 / 372
print(f"C4 = {C4:.9f} (A: .184254015)")
rng = np.random.default_rng(169)
for MT in (30.0, 300.0):
    W = rng.exponential(size=400_000)
    a = 15 * math.pi / 64 * MT**4
    # invert a (sinh 2y - 2y) = W by Newton from the small-y guess
    yy = (W / (a * 4 / 3))**(1 / 3) / 1
    for _ in range(40):
        f = a * (np.sinh(2 * yy) - 2 * yy) - W
        yy -= f / (a * (2 * np.cosh(2 * yy) - 2))
    k_mc = np.mean(np.sinh(yy)**2) / (6 * 62 / 75)  # m = M = T units folded: m=1, T=1, M=MT
    k_lead = C4 * MT**(-8 / 3)
    print(f"  MT={MT:g}: Monte Carlo k/(m^2 T^-1) = {k_mc:.6e}, leading C4 (MT)^(-8/3) = {k_lead:.6e}, ratio {k_mc/k_lead:.4f}")

print("\n== 3. Elimination of the density ==")
m, k, sig, V = s.symbols('m k sigma V', positive=True)
kC = C4s = s.Symbol('C4', positive=True)
k_expr = C4s * m**2 * M**s.Rational(-8, 3) * (1 / m)**s.Rational(-11, 3)  # T = 1/m
lhs = (k_expr**3 * sig**4 * V**2).subs(sig, M**2 / s.sqrt(V))
assert s.simplify(lhs - C4s**3 * m**17) == 0
print("k^3 sigma^4 V^2 = C4^3 m^17 with sigma^2 = M^4/V and T = 1/m: OK")
Mp = 2.435e18  # GeV, one element per reduced Planck four-volume
for name, mg in [('.01 eV neutrino', 1e-11), ('.05 eV neutrino', 5e-11), ('electron', 0.51099895e-3), ('proton', 0.93827209)]:
    kk = C4 * mg**(17 / 3) * Mp**(-8 / 3)
    G = 3 * kk / (6.582119569e-25 * mg**2)  # Gamma = 3k/(hbar m^2), hbar in GeV s
    print(f"  {name}: k = {kk:.3e} GeV^3, Gamma = {G:.3e} s^-1, axis velocity variance rate = {2*G*(2.99792458e8)**2/3:.3e} m^2/s^3")

print("\n== 4. Composition bound ==")
for trial in range(2000):
    A = rng.integers(2, 20)
    X = rng.normal(size=(A, A + 3))
    C = X @ X.T  # any covariance of constituent kicks (per axis)
    kcm = C.sum()
    bound = np.sqrt(np.diag(C)).sum()**2
    assert kcm <= bound * (1 + 1e-12)
print("  k_CM <= (sum sqrt k_i)^2 for 2000 random covariances: OK (Cauchy-Schwarz)")
print(f"  87^(11/3) = {87**(11/3):.4e} (A: 1.293e7)")
print("  A power law k ~ m^p is composable only for 1 <= p <= 2: p=1 independent kicks, p=2 fully coherent.")
print("  CSL heating sits inside this window (m^2 below r_C, m above), the Compton swerve rule (p = 17/3) does not.")
print("  Universal velocity kicks at a fixed horizon T give p = 2 exactly: the coherent edge, i.e. equivalence-principle noise.")

print("\n== 5. Ruler sample sizes ==")
c = 3.24983
print(f"  1% RMS: N = {(c/0.01)**2:,.0f} (A: about 106,000); 95% two-sided: N = {(1.959964*c/0.01)**2:,.0f} (A: about 406,000)")

print("\n== 6. Visible-sector numbers ==")
h, c0, eV = 6.62607015e-34, 2.99792458e8, 1.602176634e-19
Gp = 3 * C4 * 0.93827209**(17 / 3) * Mp**(-8 / 3) / (6.582119569e-25 * 0.93827209**2)
mc2 = 0.93827209e9 * eV
q = 3600 * 2 * Gp * mc2 / (3 * h * (17.845e6 - 10e3))
print(f"  Penning trap extra cyclotron quanta per hour = {q:.4e} (A: 1.8913e-6)")
alpha = 1 / 137.035999
atoms = 1e6 / 131.293 * 6.02214076e23
rate = 4 * alpha / (3 * math.pi * 131) * Gp * 3.15576e7 * math.log(30 / 20) * atoms
print(f"  xenon 20-30 keV, Z_eff = 1: {rate:,.0f} photons per tonne-year (A: 85,960); Z_eff = 54: {rate*54**2:.4e} (A: 2.507e8)")

print("\n== 7. Beam cascade timing ==")
for lam, E in [(7e-4, 7.144e14), (2e-5, 7.144e11)]:
    Tb = 1.03188e-4
    G22 = lam**2 * Tb**2 / (768 * math.pi * E)
    Hs = 2.2e-18 * 6.582119569e-16
    print(f"  lambda={lam}: Gamma22/H = {G22/Hs:.3f}, unhit after .01/H = {math.exp(-0.01*G22/Hs):.4f},"
          f" 99% cascade in {8.406/(G22/Hs):.2f} Hubble times")
# Gamma(3,1) 99% quantile
lo, hi = 0.0, 50.0
for _ in range(200):
    mid = (lo + hi) / 2
    cdf = 1 - math.exp(-mid) * (1 + mid + mid * mid / 2)
    lo, hi = (mid, hi) if cdf < 0.99 else (lo, mid)
print(f"  Gamma(3) 99% quantile = {lo:.4f} (A: 8.406)")

print("\n== 8. B estimate: the universal channel is gravity, and locally it is only tidal ==")
H0 = 2.2e-18
for ell in (1.0, 1e3, 1.5e11):
    # everpresent Lambda gives delta rho/rho_c of order one on the Hubble scale with correlation time ~1/H
    tidal = H0**2 * ell  # relative acceleration across a baseline ell, m/s^2
    rate = tidal**2 / H0  # velocity variance growth rate, m^2/s^3
    print(f"  baseline {ell:.1e} m: tidal acceleration noise ~ {tidal:.1e} m/s^2, relative velocity variance rate ~ {rate:.1e} m^2/s^3")
print(f"  compare A's proton swerve rate 3.7e-9 m^2/s^3 and the LAW-0168 trial 2.58e-18 m^2/s^3")
print("  A composable noise that couples like gravity is safe but locally invisible; a visible one breaks universality.")
