# Agent B checks for LAW-0170 (PR #371)

`recoil170_b.py` uses NumPy and SymPy only. Run with `python recoil170_b.py`; output is in `recoil170_b.out`.

1. Composition: interior powers such as m^1.5 and m^1.2 break the three-body covariance identity; a m + b m^2 passes; N-body covariance stays positive for a, b >= 0.
2. Projector P_ab = eta_ab + k_a k_b/s: conserved, trace 3, P_00 = q^2/s (SymPy).
3. Cone window K_L agrees with a direct cone integral to 1e-16; a massive shell gives variance slope -4.997 in L.
4. Homogeneous drive: x = 0.12911, s = 0.9276813, B = 0.423801, rms dH/H = 0.30196.
5. White photon trial: S0 = 8.091e-25 (V/m)^2/Hz, 3-20 keV intensity 6.420e-10 erg/s/cm^2/deg^2, ratio 20.06, energy 1.559e-16 J/m^3.
