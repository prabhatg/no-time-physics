# Agent B independent checks of LAW-0318 (#675)
import numpy as np, scipy.linalg as la
rng = np.random.default_rng(318)
print("== 1. Opposite-insertion phase slope: -d/dt[arg C_F + arg C_-F] = g^2 sum a_i F_i^2 ==")
# two rotor links truncated to |L| <= 4, plus a random Hermitian kinetic term that does not involve L
K = 4; d = 2*K+1; Ls = np.arange(-K, K+1)
L1 = np.kron(np.diag(Ls), np.eye(d)); L2 = np.kron(np.eye(d), np.diag(Ls))
g2, a = 1.7, (0.8, 1.3)
X = rng.normal(size=(d*d, d*d)) + 1j*rng.normal(size=(d*d, d*d)); Kin = 0.3*(X + X.conj().T)
def H(F): return 0.5*g2*(a[0]*(L1+F[0]*np.eye(d*d))@(L1+F[0]*np.eye(d*d)) + a[1]*(L2+F[1]*np.eye(d*d))@(L2+F[1]*np.eye(d*d))) + Kin
psi = rng.normal(size=d*d) + 1j*rng.normal(size=d*d); psi /= np.linalg.norm(psi)
F = (0.7, -0.4); dt = 1e-6
def C(F, t): return psi.conj() @ la.expm(1j*H((0, 0))*t) @ la.expm(-1j*H(F)*t) @ psi
slope = -(np.angle(C(F, dt)) + np.angle(C((-F[0], -F[1]), dt)))/dt
print(f"  numerical {slope:.6f}  vs  g^2 sum a F^2 = {g2*(a[0]*F[0]**2 + a[1]*F[1]**2):.6f}  (any state, any field-independent kinetic term)")

print("\n== 2. Quarter-charge failure already present on the regular chain ==")
print(open('schwinger.out').read().strip())
print("  -> without a mass counterterm the regular staggered chain at a = 0.5 (12-14 sites) gives 0.0138 and 0.0133,")
print("     the same pattern as the shared-cut values 0.012148 and 0.010640. The LAW-0316 regular chain passed the light")
print("     test only with a mass counterterm. The known lattice correction is m_lat = m - e^2 a/8 (Dempsey, Klebanov,")
print("     Pufu and Sogaard, 2023); on an irregular cut the spacing varies, so the counterterm must vary link by link.")
print("     B's 12-14 site size-difference estimate is too small to fix the sign convention; larger chains are needed.")
