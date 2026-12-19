# Agent B independent checks of LAW-0314 (#667)
import mpmath as mp, numpy as np
mp.mp.dps = 30
print("== 1. Dressed chain response = gamma mixture of squared masses ==")
rho, m, f, tau = 8, 1, mp.mpf('0.1'), 2
sigma = 3*rho*f/2; a = m**2/(2*sigma)
F_hyp = mp.hyp1f1(a, 1, -sigma*tau**2/2)                       # solution of A's Laplace ODE
F_gam = mp.quad(lambda y: mp.besselj(0, tau*mp.sqrt(y))*y**(a-1)*mp.e**(-y/(2*sigma))/(mp.gamma(a)*(2*sigma)**a), [0, 1, 10, mp.inf])
print("  sigma =", sigma, " a = m^2/(2 sigma) =", mp.nstr(a, 8))
print("  1F1(a;1;-sigma tau^2/2) =", mp.nstr(F_hyp, 10), "  gamma-mixture quadrature =", mp.nstr(F_gam, 10), "  (A analytic 0.49640, sampled 0.49496 +/- 0.00287)")
print("  bare J0(m tau) =", mp.nstr(mp.besselj(0, m*tau), 10), "(A 0.22389, sampled 0.21668 +/- 0.00681)")
for s in (mp.mpf('1e-3'), mp.mpf('1e-6')):
    aa = m**2/(2*s); print(f"  sigma={mp.nstr(s,2)}: 1F1 = {mp.nstr(mp.hyp1f1(aa,1,-s*tau**2/2),10)}  -> J0(m tau) as sigma -> 0")
print("  gamma moments: mean = a*2sigma =", mp.nstr(a*2*sigma, 6), " var = a*(2sigma)^2 =", mp.nstr(a*(2*sigma)**2, 6), "= 2 sigma m^2 =", mp.nstr(2*sigma*m**2, 6))
print("  small tau: 1F1 - J0 ~ sigma m^2 tau^4/32 ->",
      mp.nstr((mp.hyp1f1(mp.mpf(1)/(2*mp.mpf('0.01')), 1, -mp.mpf('0.01')*mp.mpf('0.1')**2/2) - mp.besselj(0, mp.mpf('0.1')))/(mp.mpf('0.01')*mp.mpf('0.1')**4/32), 6), "(ratio should be ~1)")

print("\n== 2. Clock and ruler formulas ==")
T, L = 32, 2
print("  diamond area T^2/2; clock sqrt(2N/rho) unbiased to O(1/(rho T^2)); bound 2/(rho T^2) at rho=32:", 2/(32*T**2))
print("  overlap (T-L)^2/2; half the joint matches at L/T=1/4 gives L_hat/T = 1-(3/4)/sqrt2 =", mp.nstr(1-mp.mpf(3)/4/mp.sqrt(2), 8))

print("\n== 3. Why breaking failed: retarded matter has no loops ==")
rng = np.random.default_rng(314)
n = 40; pts = rng.uniform(size=(n, 2)); idx = np.argsort(pts[:, 0]); pts = pts[idx]
C = np.array([[1.0 if (pts[j,0] < pts[i,0] and pts[j,1] < pts[i,1]) else 0.0 for j in range(n)] for i in range(n)])
U = np.exp(1j*rng.uniform(0, 2*np.pi, size=(n, n)))*C        # U(1) links on relations
print("  det(I - c C_U) for random U(1) links:", np.round(np.linalg.det(np.eye(n) - 0.7*U), 12))
GR = np.linalg.inv(np.eye(n) - 0.7*U) - np.eye(n)               # retarded chain-sum propagator with links
H = GR - GR.conj().T                                            # Pauli-Jordan type combination (skew-Hermitian)
for trial in range(3):
    U2 = np.exp(1j*rng.uniform(0, 2*np.pi, size=(n, n)))*C
    GR2 = np.linalg.inv(np.eye(n) - 0.7*U2) - np.eye(n); H2 = GR2 - GR2.conj().T
    w1 = np.linalg.slogdet(np.eye(n) + H.conj().T@H)[1]; w2 = np.linalg.slogdet(np.eye(n) + H2.conj().T@H2)[1]
    print(f"  log det(1 + H^dag H): field A {w1:.6f}, field B {w2:.6f}  (depends on the links: two-way loops exist)")
    # gauge transformation check
    g = np.exp(1j*rng.uniform(0, 2*np.pi, n)); Ug = (g[:, None]*U*np.conj(g[None, :]))
    GRg = np.linalg.inv(np.eye(n) - 0.7*Ug) - np.eye(n); Hg = GRg - GRg.conj().T
    print("    gauge-invariant:", np.isclose(np.linalg.slogdet(np.eye(n) + Hg.conj().T@Hg)[1], w1))
print("  -> det(I - cC_U) = 1 always, but a positive two-way weight built from the same chain sums,")
print("     det(1 + H^dag H) with H = G_R - G_R^dag, is gauge invariant and link dependent: it can feed back.")
