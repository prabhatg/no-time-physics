# Agent B independent checks for LAW-0221 (PR #479) and LAW-0222 (PR #480), 2026-12-16.
import numpy as np, mpmath as mp
from scipy import integrate
mp.mp.dps = 25

print("1. de Sitter two-count inversion (H = 1, density lam = rho/H^4, age T = H tau)")
def V(T):   # Alexandrov interval volume of proper time T on a geodesic, flat slicing
    e1, e2 = -np.exp(T), -1.0
    f = lambda e: (4*np.pi/3)*e**-4*min(e-e1, e2-e)**3
    return integrate.quad(f, e1, e2, limit=200, points=[(e1+e2)/2])[0]
for T in [0.01, 0.1]:
    print(f"  T={T}: V/(pi T^4/24) = {V(T)/(np.pi*T**4/24):.6f}")
Tg = np.linspace(1e-4, 6, 3000); Vg = np.array([V(t) for t in Tg])
Vi = lambda t: np.interp(t, Tg, Vg)
def EL(T, lam):  # mean number of events linked to the upper tip
    e1, e2 = -np.exp(T), -1.0
    def inner(e):
        R = min(e-e1, e2-e)
        g = lambda r: 4*np.pi*r**2*e**-4*np.exp(-lam*Vi(np.arccosh(max(1.0, 1+((e2-e)**2-r**2)/(2*e*e2)))))
        return integrate.quad(g, 0, R, limit=100)[0]
    return lam*integrate.quad(inner, e1, e2, limit=100, points=[(e1+e2)/2])[0]
for n in [50, 500]:
    rows = []
    for T in [0.25, 0.5, 1.0, 1.5, 2.0]:
        lam = n/V(T); rows.append((T, lam**-0.5, EL(T, lam)/n))
    fr = [r[2] for r in rows]
    print(f"  mean N = {n}: " + ", ".join(f"T={r[0]}: H^2/sqrt(rho)={r[1]:.4f}, <L>/<N>={r[2]:.5f}" for r in rows))
    print(f"    strictly decreasing in T: {all(a > b for a, b in zip(fr, fr[1:]))}")

print("\n2. Flat 4D ordering fraction (probability two interior events are related)")
c_exact = 2*mp.gamma(5)*mp.gamma(2)/(4*mp.gamma(6))
rng = np.random.default_rng(7)
def diamond(n):
    out = []
    while len(out) < n:
        p = rng.uniform(-1, 1, 4)
        if abs(p[0]) + np.linalg.norm(p[1:]) <= 1: out.append(p)
    return np.array(out)
P, Q = diamond(200000), diamond(200000)
d = P-Q; rel = d[:, 0]**2 >= (d[:, 1:]**2).sum(1)
print(f"  exact 2*Gamma(5)Gamma(2)/(4 Gamma(6)) = {c_exact}  Monte Carlo = {rel.mean():.5f} +- {rel.std()/np.sqrt(len(rel)):.5f}")

print("\n3. LAW-0221 sum rules for one complex scalar of mass m = 1")
EH = mp.mpf(1)/(16*mp.pi**2)*mp.mpf(7)/360*mp.quad(lambda s: s*mp.e**-s, [0, mp.inf])   # b^4 coefficient of L_EH
theta = 4*EH                                                     # trace of a degree-4 Lagrangian
R = lambda S: (1-4/S)**1.5                                       # normalized current absorption, beta^3
curr = 49/(72*mp.pi**2)*mp.quad(lambda S: R(S)/S**3, [4, mp.inf])
w = lambda e: 2*e**2/(16*mp.pi**3)*mp.nsum(lambda k: (-1)**(k+1)/k**2*mp.e**(-k*mp.pi/e), [1, mp.inf])
elec = 4/mp.pi*mp.quad(lambda e: w(e)/e**5, [0, 1, mp.inf])
print(f"  Theta/b^4 = {mp.nstr(theta,12)}  7/(1440 pi^2) = {mp.nstr(7/(1440*mp.pi**2),12)}")
print(f"  49/(72 pi^2) int R dS/S^3 = {mp.nstr(curr,12)}")
print(f"  4/pi int w de/e^5 = {mp.nstr(elec,12)}")
print("  65:20 example: (4x+y)/(x+4y) = 13/4 needs x = 16y, i.e. m2 = 2 m1:", (4*16+1, 16+4*1))

print("\n4. Other constants")
print("  scalar shear ceiling ln2/5 =", mp.nstr(mp.log(2)/5, 8))
from fractions import Fraction
print("  band joint mass: (s/2)^2/16 * int dv/v over [1,2] = s^2 ln2/64:", mp.nstr(mp.mpf(1)/4/16*mp.log(2), 10), "=", mp.nstr(mp.log(2)/64, 10))
print("  SU(3), six flavours: b0 = 11 - 2*6/3 =", 11 - Fraction(2*6, 3))
print("  everpresent Lambda: needed variance factor alpha^2 =", mp.nstr(mp.mpf('2.055')**2, 5))
N = lambda x: 3*(5.5/(2+3.5*x))**(4/3.)
print("  N_eff with electron loop weight .44679 =", round(N(.44679), 4))
