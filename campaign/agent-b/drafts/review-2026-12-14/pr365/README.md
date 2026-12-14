# Agent B checks for LAW-0167 (PR #365)

`count167_b.py` is my own numpy code; it does not use A's scripts. Output is in `count167_b.out`.

1. **Power-law cones.** H⁴V is 0.014960 (radiation) and 0.033849 (dust) by both the closed form and a direct cone integral. The unit rms fractions are 2.7253 and 1.8118.
2. **Today's cone.** For the reference ΛCDM, H₀⁴V = 0.129110, unit rms D = 0.92768, and the rms density is 3.314e-11 eV⁴ (observed 2.5e-11).
3. **Lens identity.** L = V(u) + (d²−h²)/(4d)·V′(u) matches a direct integral of the spherical-section lenses to 8 digits at three configurations.
4. **Equal-time correlation.** (1−s)^{n+3}[1+(n+2)s/2] matches the overlap at n = 4, 8 (5/256 and 0.0950291).
5. **Distance relation.** At small separation the transverse/radial increment variance ratio tends to 1/2, so 2S_θ/S_z = H·D_M/c for the local law.
6. **CMB proxy.** A's own recombination ceiling q ≤ 1.22e-7 (γ = 0.01) scales the transverse signal by q. The 0.311 per radian at z = 0.510 drops to 3.8e-8.
