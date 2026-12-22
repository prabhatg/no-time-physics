"""Agent B independent checks of LAW-0409 (#870)."""
import numpy as np
# 1. The proposed coupling Y_D = |det Ye|/smax(Ye) (Ye^dagger)^{-1}: singular values are (y_mu, y_e, y_e y_mu / y_tau)
rng = np.random.default_rng(409)
d_e, d_mu, d_tau = 0.4976136e-3, 104.8295e-3, 1.7768  # GeV, A's Dirac-scale inputs for e and mu; tau approximate
U = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]; V = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
Ye = U @ np.diag([d_e, d_mu, d_tau]) @ V.conj().T
YD = abs(np.linalg.det(Ye))/np.linalg.svd(Ye, compute_uv=False).max() * np.linalg.inv(Ye.conj().T)
s = np.sort(np.linalg.svd(YD, compute_uv=False))[::-1]
print("singular values of Y_D (GeV):", s, " expected", d_mu, d_e, d_e*d_mu/d_tau)
# Y_D is diagonal in the same left basis as Ye (up to swap): with equal heavy masses the light matrix has no lepton mixing
mnu = YD.T @ YD          # equal heavy masses, up to scale
Ul = np.linalg.svd(Ye)[0]
off = Ul.conj().T @ (YD @ YD.conj().T) @ Ul
print("off-diagonal fraction of Y_D Y_D^+ in charged-lepton basis:", np.abs(off - np.diag(np.diag(off))).max()/np.abs(off).max())
# 2. Exterior-power bound: m_high m_mid <= (d_mu d_e)^2/(M1 M2) => sqrt(M1M2) <= d_mu d_e / sqrt(m_high m_mid)
lo = np.sqrt(np.sqrt(6.998e-5*2.166e-3))*1e-9   # GeV, five-error lower endpoints used by A
print(f"sqrt(M1M2) bound with no slack factor: {d_mu*d_e/lo:.3e} GeV; A's 5.544e6 includes a frozen slack factor F ~ {5.5442145e6/(1.01**2*d_mu*d_e/lo):.2f}")
# 3. check largest Dirac mass and suppression
print(f"top-like/y_mu ratio ~ {106.3/ (d_mu*1e3) *1e3:.0f} (A: 1013.9 with its own top-like normalization)")
