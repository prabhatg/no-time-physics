# Agent B check of LAW-0511 (#1090)
import numpy as np
# 1. Penning-trap scale: cyclotron and anomaly frequencies (Fan et al. 2209.13084 setup)
e=1.602176634e-19; me=9.1093837015e-31; a=0.00115965218059
for B in (5.3,5.36):
    fc=e*B/(2*np.pi*me); print(f"1. B={B} T: cyclotron {fc/1e9:.1f} GHz, anomaly a*fc {a*fc/1e9:.4f} GHz")
print(f"   A's doublet 42-43 GHz vs measured 0.173 GHz: {42/0.173:.0f} to {43/0.173:.0f} times too large")
# 2. Two-band Dirac limit of A's identity |J|^2/(2 b h) = dlog(2b)/dlog t
for t,v,k in ((0.5,1.0,1e-4),(0.3,0.7,1e-4)):
    H=lambda q: np.array([[t,v*q],[v*q,-t]])
    E=lambda q: np.linalg.eigvalsh(H(q))[1]
    b=E(0); h=(E(k)+E(-k)-2*E(0))/(2*k*k)       # E = b + h k^2
    J=v                                          # interband matrix element of dH/dk
    lhs=J**2/(2*b*h); rhs=1.0                    # b=t so dlog(2b)/dlog t=1
    print(f"2. pure two-band t={t} v={v}: lhs {lhs:.6f}, rhs {rhs:.6f}")
print("   Both sides are 1 when all curvature comes from the one pair channel; A's .96093 and .21691 measure how much of the curvature the moved edge leaves in that channel (a k.p effective-mass sum rule, model-specific).")
# 3. A's Hubble side check: passive loss P<1 on distant candles
for P in (0.95,0.9):
    print(f"3. survival {P}: H_inferred/H_true = {np.sqrt(P):.4f} (lowers H; ladder reads high, so loss has the wrong sign)")
print(f"   needed differential shift with adjusted values 72.30/69.52 = {72.30/69.52:.4f}")
