"""Agent B checks of LAW-0411 (#874), using A's neutral.log and box.log values."""
import math
MI, gR = 513974356.0, 0.567          # A's central 3221 M_I and mid g_R from box.log
vR = MI/gR
Mpl, MU = 2.435e18, 2.67961915e16
print(f"v_R ~ {vR:.3e} GeV (A's heaviest neutral state 9.017e8 GeV)")
print(f"Planck-suppressed Majorana v_R^2/M_Pl ~ {vR**2/Mpl:.3f} GeV (A ceiling 0.62 GeV over the box)")
print(f"Unification-suppressed v_R^2/M_U ~ {vR**2/MU:.1f} GeV (A ceiling 116 GeV over the box)")
print(f"Required second Majorana mass > 124,000 GeV: shortfall x{124000/116:.0f} (U-scale), x{124000/0.62:.0f} (Planck)")
print("1 eV ceiling scaling: 124202 GeV * 0.0642 =", round(124202.18*0.0642, 1), "GeV (A: 7973.8)")
# My earlier claim (#873): some neutral non-heavy state >= sigma_2(M_D). A's row-4 spectrum:
d = [103.1988435, 0.3512739014, 0.0007629809807]
base = [901709397.0, 18.9584141, 18.9584027, 0.105132829, 0.105132825, 2.13560939e-13]
print(f"row 4: sigma_2(M_D) = {d[1]:.4f} GeV; non-heavy neutral states {base[1:]} -> largest {max(base[1:]):.2f} GeV >= sigma_2: {max(base[1:]) >= d[1]}")
print("pairs 18.958414/18.958403 and 0.1051328/0.1051328 GeV are split, so they are pseudo-Dirac rather than exact Dirac pairs, as A says")
