"""Agent B independent checks for LAW-0170 (PR #371). NumPy and SymPy only."""
import math
import numpy as np
import sympy as s

print("== 1. Composition: only k = a m + b m^2 is consistent for mass-only laws ==")


def C(k, m1, m2):  # covariance of two disjoint parts, if variance depends on mass only
    return (k(m1 + m2) - k(m1) - k(m2)) / 2


for name, k in [("m", lambda m: m), ("m^2", lambda m: m * m), ("2m+3m^2", lambda m: 2 * m + 3 * m * m),
                ("m^1.5", lambda m: m**1.5), ("m^1.2", lambda m: m**1.2)]:
    m1, m2, m3 = 1.0, 2.0, 3.5
    lhs = C(k, m1 + m2, m3)
    rhs = C(k, m1, m3) + C(k, m2, m3)
    print(f"  k = {name:8s}: Cov(1+2,3) - Cov(1,3) - Cov(2,3) = {lhs - rhs:+.6f}")
print("  Covariance is additive in each argument, so it must be b m1 m2, leaving k - b m^2 additive = a m.")
print("  B's earlier window 1 <= p <= 2 was too broad for mass-only laws: interior powers fail this test.")
# PSD for N equal bodies: eigenvalues a m + N b m^2 and a m
a, b, m = 0.3, 0.7, 1.3
for N in (2, 10, 1000):
    Cmat = a * m * np.eye(N) + b * m * m * np.ones((N, N))
    assert np.linalg.eigvalsh(Cmat).min() > -1e-9
print("  a, b >= 0 give positive covariance for any number of bodies: OK")

print("\n== 2. Conserved trace projector and the light-cone condition ==")
w, q, tau = s.symbols('omega q tau', positive=True)
sv = w**2 - q**2
eta = s.diag(-1, 1, 1, 1)
kl = s.Matrix([-w, q, 0, 0])            # lower-index k_a with signature -+++
P = eta + kl * kl.T / sv                 # eta_ab + k_a k_b / s
ku = eta.inv() * kl
assert s.simplify((ku.T * P)) == s.zeros(1, 4)                       # conserved
assert s.simplify((eta.inv() * P).trace() - 3) == 0                 # trace 3
assert s.simplify(P[0, 0] - q**2 / sv) == 0
print("  P_ab = eta_ab + k_a k_b/s is conserved with trace 3; T_00 part = tau q^2/(3 s): OK")
print("  so Var T_00 >= q^4/(9 s^2) Var(tau), which diverges at the light cone unless the trace spectrum")
print("  vanishes there fast enough; a white trace has orbit weight ~ ds near s = 0, and int ds/s^2 diverges.")

print("\n== 3. Cone window formula and the L^-5 rate for a massive shell ==")
u = np.linspace(0, 1, 40001)


def KL(A, B):
    f = np.exp(1j * B * u) * (np.sin(A * u) - A * u * np.cos(A * u))
    return 12 / A**3 * np.trapezoid(f, u)


# direct check against the cone integral (spatial ball transform)
Lc, qq, ww = 3.0, 0.7, 1.9
t = np.linspace(0, Lc, 40001)
ball = 4 * np.pi * (np.sin(qq * t) - qq * t * np.cos(qq * t)) / qq**3
direct = np.trapezoid(np.exp(1j * ww * t) * ball, t) / (np.pi * Lc**4 / 3)
print(f"  K_L formula vs direct cone integral: {abs(KL(Lc*qq, Lc*ww) - direct):.2e}")
var = []
Ls = [20, 40, 80, 160]
for L in Ls:
    qs = np.linspace(1e-4, 3.0 / L, 600)   # dominant region q < few/L
    om = np.sqrt(qs**2 + 1.0)              # mass shell s = 1
    Wt = np.exp(-(om**2 + qs**2) / 8)
    vals = np.array([abs(KL(L * a_, L * b_))**2 for a_, b_ in zip(qs, om)])
    var.append(np.trapezoid(qs**2 / (2 * om) * vals * Wt**2, qs))
slope = np.polyfit(np.log(Ls), np.log(var), 1)[0]
print(f"  massive-shell variance vs depth L: log-log slope {slope:.3f} (A: -5; Poisson count needs -4)")

print("\n== 4. Homogeneous cosmological drive: delta H / H ==")
yy = np.linspace(0, 1, 200001)


def F(U):
    y = yy * U
    return np.trapezoid((1 - np.exp(-y))**3, y)


U = 0.72622604
x = 4 * math.pi * F(U) / 3
sg = 1 / (3 * math.sqrt(x))
v = np.linspace(0, U, 4001)
Cv = np.array([F(U - vi) for vi in v]) / F(U)
B = 4 * np.trapezoid(Cv * np.exp(-4 * v), v)
print(f"  x = H^4 V = {x:.5f} (A: .12911), s = {sg:.7f} (A: .9276813), B = {B:.6f} (A: .4238010)")
print(f"  rms dH/H = s sqrt(B)/2 = {sg*math.sqrt(B)/2:.5f} (A: .30196)")

print("\n== 5. White photon trial against the X-ray background ==")
e, mp, eps0, c, h = 1.602176634e-19, 1.67262192e-27, 8.8541878128e-12, 2.99792458e8, 6.62607015e-34
D = 3.711911458e-9
S0 = 2 * D * (mp / e)**2
uf = 3 * eps0 * S0
df = 17e3 * e / h
I = c * uf * df / (4 * math.pi)
Ic = I * 1e3 * (math.pi / 180)**2
print(f"  S0 = {S0:.5e} (V/m)^2/Hz (A: 8.09100e-25); 3-20 keV intensity {Ic:.4e} erg/s/cm^2/deg^2 (A: 6.420e-10)")
print(f"  ratio to 3.2e-11 ceiling = {Ic/3.2e-11:.2f} (A: 20.06); total to 30 keV {uf*30e3*e/h:.4e} J/m^3 (A: 1.559e-16)")

print("\n== 6. Link to B's two-count note ==")
print("  The theorem removes a k = 0 offset by hypothesis. A global Lambda per history is exactly that offset,")
print("  so the theorem forbids the volume count acting locally and leaves it as one global number, as the note says.")
print("  The homogeneous drive in section 4 is that global channel, and its linear version already fails at 30%.")
