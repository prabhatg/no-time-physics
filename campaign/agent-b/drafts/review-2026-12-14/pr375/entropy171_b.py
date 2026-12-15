"""Agent B independent checks for LAW-0171 (PR #375), and the fluctuation-theorem reading of its ratio of two."""
import math
import sympy as s

print("== 1. Stochastic inflation projected on horizon entropy (symbolic) ==")
phi, M = s.symbols('phi M', positive=True)
H = s.Function('H')(phi)
S = 8 * s.pi**2 * M**2 / H**2
Sphi = s.diff(S, phi)
eps = 2 * M**2 * (s.diff(H, phi) / H)**2
dphidn = -2 * M**2 * s.diff(H, phi) / H
b = s.simplify(Sphi * dphidn)
v = s.simplify(Sphi**2 * H**2 / (4 * s.pi**2))
print("  drift b - 2 eps S =", s.simplify(b - 2 * eps * S))
print("  variance rate v - 2 b =", s.simplify(v - 2 * b))
print("  P_zeta = H^2/(8 pi^2 eps M^2) equals 2/b:", s.simplify(H**2 / (8 * s.pi**2 * eps * M**2) - 2 / b) == 0)
print("  P_t = 2H^2/(pi^2 M^2) equals 16/S:", s.simplify(2 * H**2 / (s.pi**2 * M**2) - 16 / S) == 0)

print("\n== 2. The ratio of two is the Gaussian form of an integral fluctuation theorem ==")
bb, n = s.symbols('b n', positive=True)
# Gaussian increment with drift b, variance v per e-fold: d/dn E[exp(-X)] = -b + v/2
vv = s.symbols('v', positive=True)
print("  d/dn log E[e^-dS] for drift b, variance v:", -bb + vv / 2, "-> zero exactly when v = 2b")
z, rp = s.symbols('z r_plus', positive=True)
rm = rp * s.exp(-z)
gen = rp * (s.exp(-z) - 1) + rm * (s.exp(z) - 1)
print("  reversible jumps with r+/r- = e^z: d/dn E[e^-dS] =", s.simplify(gen), "(fluctuation theorem holds exactly)")
drift = (rp - rm) * z
var = (rp + rm) * z**2
kappa = s.simplify(var / (2 * drift))
print("  but their variance/(2 drift) =", kappa, "= (z/2) coth(z/2)")
for zz in [0.1, math.log(2), 1.0, math.log(3), 2.0, 36.276]:
    k = zz / 2 / math.tanh(zz / 2)
    print(f"    step z = {zz:8.4f} nats: kappa = {k:.5f}")
# largest step within 1.4%
lo, hi = 1e-6, 2.0
for _ in range(100):
    mid = (lo + hi) / 2
    if mid / 2 / math.tanh(mid / 2) < 1.014:
        lo = mid
    else:
        hi = mid
print(f"  kappa <= 1.014 needs a step z <= {lo:.4f} nats ({lo/math.log(2):.3f} bits); 36.276/z -> {math.ceil(36.276/lo)} substeps (A: 89)")

print("\n== 3. What a step size does to the inflationary consistency relation ==")
print("  If curvature power is read from entropy variance, P_zeta = 2 kappa / b, so r = 16 eps / kappa = -8 n_t / kappa.")
for name, zz in [("one bit, ln 2", math.log(2)), ("ln 3 (Bekenstein-Mukhanov style)", math.log(3))]:
    k = zz / 2 / math.tanh(zz / 2)
    print(f"  {name:34s}: r/(-8 n_t) = {1/k:.4f}")

print("\n== 4. A's pivot numbers ==")
Sp, bp = 1.912e12, 9.529e8
e = bp / (2 * Sp)
print(f"  eps = {e:.4e}, r = 16 eps = {16*e:.6f} (A: .003988), P_zeta = 2/b = {2/bp:.4e}")
print(f"  needed c F = 4 eps = {4*e:.6f} (A: .000997)")
c = 20 * math.pi / math.sqrt(3)
F = 1.17102
print(f"  c = 20 pi/sqrt3 = {c:.4f} (A: 36.276); c F = {c*F:.3f} (A: 42.48); ratio {c*F/(4*e):,.0f} (A: 42,609)")
a4 = math.sqrt(3) / 10
print(f"  independent floor: .085^2/37 = {.085**2/37:.6f}; times c / a4 = {c*.085**2/37/a4:.4f} (A: > .04)")
print(f"  correlation needed for two cuts 1 - 2 eps/(cF) = {1-2*e/(c*F):.8f} (A: .99998827)")

print("\n== 5. Order of magnitude of the primordial tensor strain at 100 Hz ==")
H0 = 67.4e3 / 3.0857e22
Om_r = 9.1e-5
Pt = 16 * e * 2.1e-9 / 1 * (1 / (16 * e)) * 16 * e   # = r * P_zeta
Pt = 16 * e * 2.1e-9
Om = 3 / 128 * Om_r * Pt * 0.4   # radiation-era transfer, rough (g* and tilt factor 0.4)
f = 100.0
Sh = 3 * H0**2 * Om / (2 * math.pi**2 * f**3)
print(f"  Omega_gw ~ {Om:.2e}, strain ASD ~ {math.sqrt(Sh):.2e} /sqrt(Hz) (A: 1.08e-30, rough agreement expected)")
