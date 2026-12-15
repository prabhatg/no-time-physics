"""Agent B checks of LAW-0172 horizon arithmetic and the Ito correction."""
import math
import sympy as s

print("== 1. Ito correction D S'' in slow-roll parameters ==")
phi, M = s.symbols('phi M', positive=True)
V = s.Function('V')(phi)
H2 = V / (3 * M**2)
S = 8 * s.pi**2 * M**2 / H2
D = H2 / (8 * s.pi**2)
DSpp = s.simplify(D * s.diff(S, phi, 2))
epsV = M**2 / 2 * (s.diff(V, phi) / V)**2
etaV = M**2 * s.diff(V, phi, 2) / V
print("  D S'' - (4 eps_V - eta_V) =", s.simplify(DSpp - (4 * epsV - etaV)))
print("  D S'' - (8 eps_V - 2 eta_V) =", s.simplify(DSpp - (8 * epsV - 2 * etaV)), "(nonzero: A's coefficient is twice too large)")
ns, e = 0.96254, 9.529e8 / (2 * 1.912e12)
eta = (6 * e - (1 - ns)) / 2
print(f"  pivot: eps_V ~ {e:.4e}, eta_V ~ {eta:.5f}; 4eps-eta = {4*e-eta:.5f}; A's 8eps-2eta = {8*e-2*eta:.5f} (A: .03795)")

print("\n== 2. Minimal binary register and the swap counterexample ==")
c = 20 * math.pi / math.sqrt(3)
def h(z):
    p = 1 / (1 + math.exp(z)); return math.log(1 + math.exp(-z)) + z * p
for n in (53, 54, 60):
    lo, hi = 1e-9, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if n * h(mid) > c: lo = mid
        else: hi = mid
    z = lo; p = 1 / (1 + math.exp(z)); k = z / 2 / math.tanh(z / 2)
    print(f"  n={n}: z = {z:.7f} (A: .2648913/.4179706/.8820426)  1/kappa = {1/k:.6f}  swap E[e^-Q/T] = {1+(1-2*p)**2:.7f}")
print(f"  ceil(c/ln2) = {math.ceil(c/math.log(2))} (A: 53)")

print("\n== 3. Tensor targets from A's matched r and n_t ==")
for name, r, nt in [("minimal spin", .003965, -.00049853), ("ln 2", .003838, -.00049878), ("ln 3", .003635, -.00049920)]:
    g = abs(r + 8 * nt)
    print(f"  {name:12s}: sigma_r = {g/3:.3e}, sigma_nt = {g/24:.3e}")

print("\n== 4. Mode entropy identity and the concavity step ==")
x = s.symbols('x', positive=True); nu = s.symbols('nu', positive=True)
nb = nu - s.Rational(1, 2)
lhs = (nb + 1) * s.log(nb + 1) - nb * s.log(nb)
rhs = 1 + s.integrate(s.log(x), (x, nu - s.Rational(1, 2), nu + s.Rational(1, 2)))
print("  s(nu) - [1 + int ln x] at nu = 3, 17.5:", [float((lhs - rhs).subs(nu, v)) for v in (3, 17.5)])
worst = max(float(lhs.subs(nu, v)) - (1 + math.log(v)) for v in [0.5001, 0.6, 1, 2, 5, 50, 5e4])
print(f"  max of s(nu) - (1 + ln nu) on samples = {worst:.3e} (must be <= 0)")

print("\n== 5. Why species do not close the gap if the discreteness length is the species length ==")
print("  Required entropy per molecule = 2 pi M^2 l^2 / a4.  With l = 1/M it is 36.276.")
print("  With N_s species and Dvali's species scale l = sqrt(N_s)/M it is 36.276 N_s, while N_s fields give N_s x s_1.")
print("  So each species must supply 36.276 nats per molecule: the per-species shortfall (bound 24.934) is unchanged.")
print("  Only with l fixed at the Planck length do species help: N_s >= 36.276/24.934 = %.3f (bound)." % (c / 24.934))
