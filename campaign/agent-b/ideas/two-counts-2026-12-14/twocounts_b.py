"""Agent B idea note: two counts in one discrete spacetime.

Volume count (elements) -> one global Lambda per history.
Area count (horizon links) -> local length noise of each causal diamond.
NumPy and SymPy only.
"""
import math
import sympy as s

print("== 1. Verlinde-Zurek chain, rederived (l^2 = 8 pi G, natural units) ==")
L, l, beta, c = s.symbols('L l beta c', positive=True)
S = 8 * s.pi**2 * L**2 / l**2          # horizon entropy A/4G with A = 4 pi L^2
T = 1 / (4 * s.pi * L)                 # their horizon temperature
F = -beta / (2 * l**2)
assert s.simplify((F + T * S).subs(beta, 4 * s.pi * L)) == 0
dM2 = -s.diff(beta * F, beta, 2)
assert s.simplify(dM2 - 1 / l**2) == 0
dK2 = (beta**2 * dM2).subs(beta, 4 * s.pi * L)
print(f"  <dM^2> = {dM2}, <dK^2>/<K> = {s.simplify(dK2 / S)}")
phi = -l**2 * s.sqrt(dM2) / (8 * s.pi * L)
print(f"  dL^2/L^2 = -8 Phi = {s.simplify(-8 * phi)}")

print("\n== 2. Poisson horizon bits: c nats per element ==")
# Var(K) = c <K> for a Poisson count of horizon elements carrying c nats each
dM2_c = c * S / (4 * s.pi * L)**2
amp = s.simplify(l**2 * s.sqrt(dM2_c) / (s.pi * L))
print(f"  dL^2/L^2 = {amp}  (c = 2 reproduces Verlinde-Zurek; c = 1 gives 1/sqrt 2 of it)")
print("  So the noise amplitude measures sqrt(c), the entropy carried by one discrete horizon element.")

print("\n== 3. Sizes ==")
G, hbar, cl = 6.67430e-11, 1.054571817e-34, 2.99792458e8
lr = math.sqrt(8 * math.pi * G * hbar / cl**3)
print(f"  reduced Planck length l = {lr:.4e} m")
for name, arm in [('1 m bench', 1.0), ('Holometer arm 39 m', 39.0), ('LIGO arm 4 km', 4e3)]:
    for cc in (1, 2):
        frac = lr * math.sqrt(cc / 2) / (math.pi * arm)
        print(f"  {name}, c={cc}: rms dL = {math.sqrt(frac)*arm:.3e} m, strain rms {math.sqrt(frac):.3e}")
psd = lr / (math.pi * cl)
print(f"  strain power per unit bandwidth ~ (dL/L)^2 * L/c = l/(pi c) = {psd:.2e} /Hz, independent of L")
print("  Holometer reached 5.39e-44 /Hz for correlated signals between two interferometers;")
print("  Verlinde and Zurek say their signal is suppressed in that cross-correlation, so this is not an exclusion.")

print("\n== 4. Volume count used locally would be excluded at once ==")
# Sorkin: Lambda ~ 1/sqrt(V4) in any units (l cancels). For a lab diamond V4 ~ L^4: curvature ~ 1/L^2
for arm in (1.0, 4e3):
    print(f"  L = {arm:g} m: curvature fluctuation ~ 1/L^2, so dL/L ~ order one. Excluded by every interferometer.")
print("  Hence the volume count can only fix one global number per history (unimodular Lambda),")
print("  never independent local curvature. That is exactly how unimodular gravity treats Lambda.")

print("\n== 5. Area count used globally does not give Lambda ==")
H = 2.2e-18
Mp_eV = 2.435e27
Hev = H * 6.582119569e-16
rho_area = Mp_eV * Hev**3
rho_vol = 3 * Mp_eV**2 * Hev**2
print(f"  area count on the Hubble horizon: delta rho ~ M_P H^3 = {rho_area:.2e} eV^4")
print(f"  volume count (everpresent Lambda): rho ~ M_P^2 H^2 = {rho_vol:.2e} eV^4 (observed dark energy about 2.5e-11)")
print(f"  ratio {rho_area/rho_vol:.1e}: the area channel is 60 orders too small for Lambda")

print("\n== 6. Division of labor ==")
print("  global element count  -> Lambda magnitude (one number per history, conjugate to four-volume time)")
print("  local horizon links   -> horizon entropy, Einstein equation (Jacobson), modular time, lab length noise")
print("  both noises act through the metric, so they compose (p = 2, coherent within a diamond)")
print("  open numbers: Lambda coefficient, nats per link c, link density per area; entropy = A/4G fixes one,")
print("  so a measured interferometer amplitude plus Lambda would over-determine the model: a real test.")
