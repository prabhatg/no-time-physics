# Agent B checks for LAW-0305 (#648). numpy; numerical unless stated.
import numpy as np
def sj_logneg(m, kappa=1.0):
    # events: a1, a2, p1, p2, r_1..r_m ; covers p1>a1, p2>a2, r_j>a1 and r_j>a2 ; no longer chains
    n = 4 + m; L = np.zeros((n, n))
    L[2,0] = L[3,1] = kappa
    for j in range(m): L[4+j,0] = L[4+j,1] = kappa
    J = L - L.T
    w, V = np.linalg.eigh(1j*J)
    W = sum(w[k]*np.outer(V[:,k], V[:,k].conj()) for k in range(n) if w[k] > 1e-12)
    assert np.abs(W - W.T - 1j*J).max() < 1e-12
    labA, labB = [0,2], [1,3]; idx = labA + labB
    Vr = np.real(W)[np.ix_(idx, idx)]; Om = J[np.ix_(idx, idx)].copy()
    Om[2:,2:] *= -1                      # partial transpose on lab B: reverse its symplectic form
    nu = np.abs(np.linalg.eigvals(np.linalg.solve(Om, Vr)))   # symplectic eigenvalues (each twice)
    nu = np.sort(nu)[::2]
    return sum(-np.log(2*v) for v in nu if v < 0.5 - 1e-12), nu
print("== 1. Five-event family: SJ log negativity between the two lab chains vs log(1+2m)/4")
for m in [0, 1, 2, 5, 32]:
    E, nu = sj_logneg(m)
    print(f" m={m:>2}: E_N = {E:.5f}   log(1+2m)/4 = {np.log(1+2*m)/4:.5f}   PT symplectic eigs {np.round(nu,5)}")
print(" kappa-independence:", round(sj_logneg(3, 0.37)[0], 10) == round(sj_logneg(3, 1.0)[0], 10))
print("== 2. Split two-mode squeezed source (vacuum = I/2), e^{2s} = 4")
s = np.log(4)/2; loc0 = np.cosh(2*s)/2; cr0 = np.sinh(2*s)/2
print(" local, cross at k=1:", loc0, cr0, "(A: 17/16, 15/16)")
for k in [1, 2, 4, 8, 16]:
    loc = 0.5 + (loc0-0.5)/k; cr = cr0/k
    D = 2*(2*loc - 2*cr); nu = loc - cr
    print(f" k={k:>2}: D_EPR={D:.5f} (2-1.5/k={2-1.5/k:.5f})  E_N={-np.log(2*nu):.5f}")
print("== 3. Null-pulse focusing a(U)=cos z")
for name, z2 in [("calibration z^2=.04", .04), ("split k=4: z^2 = 2(2-D)/75", 2*(2-(2-1.5/4))/75)]:
    print(f" {name}: z^2={z2:.4f}, transverse ratio {np.cos(np.sqrt(z2)):.6f}")
print(" difference", round(np.cos(0.1)-np.cos(0.2), 6))
print(" fourth-root clock 3(1-z cot z)/z^2 at z^2=.04: ", (3*(1-0.2/np.tan(0.2))/0.04)**0.25)
G, c = 6.674e-11, 2.998e8
I = 1e12                                   # W/m^2, e.g. 1 MW on 1 mm^2
for Lm in [1.0, 1e3]:
    z2 = 4*np.pi*G/c**4 * (I/c) * Lm**2     # energy density I/c, crossing length L (order of magnitude)
    print(f" lab scale: intensity {I:.0e} W/m^2 over {Lm:g} m -> z^2 ~ {z2:.1e}")
