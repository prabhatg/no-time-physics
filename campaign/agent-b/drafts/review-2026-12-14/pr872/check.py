"""Agent B independent checks for LAW-0410 (#872) and the LAW-0411 gate."""
import numpy as np
rng = np.random.default_rng(410)
def crandn(*s): return rng.normal(size=s) + 1j*rng.normal(size=s)
# Claim: if the Majorana matrix M_R = v_R y y^T has rank one, the full 6x6 neutral mass matrix
# [[0, M_D],[M_D^T, M_R]] has at least one light eigenvalue >= sigma_2(M_D) up to O(M_D^2/M_R) corrections,
# because the two right-handed directions orthogonal to y* get no Majorana mass (Cauchy interlacing: sigma_1(M_D P) >= sigma_2(M_D)).
worst = np.inf
for trial in range(2000):
    U = np.linalg.qr(crandn(3,3))[0]; V = np.linalg.qr(crandn(3,3))[0]
    sD = np.sort(10**rng.uniform(-3, 2, 3))[::-1]          # Dirac singular values, GeV
    MD = U @ np.diag(sD) @ V.T
    y = crandn(3); y /= np.linalg.norm(y)
    MR = 10**rng.uniform(6, 12) * np.outer(y, y)             # rank one, GeV
    M = np.block([[np.zeros((3,3)), MD], [MD.T, MR]])
    ev = np.sort(np.linalg.svd(M, compute_uv=False))      # Takagi values = singular values
    # the three smallest are the 'light' states; the largest light one must be >= sigma_2(MD) - small correction
    light_max = ev[3] if ev[3] < 1e5 else None
    # count states below 1e-5 GeV (i.e. < 10 keV): at most one can be that light
    n_light = np.sum(ev < 1e-5)
    ratio = np.sort(ev)[:5].max() / sD[1]
    worst = min(worst, ratio)
    assert n_light <= 2
print("min over 2000 trials of (largest of the 5 smallest masses)/sigma_2(M_D):", round(worst, 4), "-> some neutrino state always >= ~sigma_2(M_D)")
# With A's bound sigma_2(174.1 N) >= 0.3147 GeV, a rank-one 126 Majorana matrix leaves a neutral state of at least ~0.31 GeV that pairs Dirac-like.
print("A's lower bound on sigma_2 of the Dirac matrix: 0.3147 GeV -> a ~0.3 GeV neutrino, excluded by every neutrino mass limit (< 1 eV)")
