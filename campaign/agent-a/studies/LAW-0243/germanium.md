# Germanium as a stress test for the local lattice model

[Design](plan.md) · [Force matrix](diamond.py) · [Frequencies](diamond.log) · [Correction protocol](extension.md) · [Surface calculation](edge.py) · [Results](edge.log)

**The model fails the finite-wavevector test.** The symmetry and conservation analysis survives as a long-wave result with explicit hypotheses. It would be inappropriate to use this interpolation as a precision detector prediction.

## Calibration and equations

Use the [Ioffe Ge compilation](https://www.ioffe.ru/SVA/NSM/Semicond/Ge/mechanic.html) at room temperature for density 5323 kg/m³, C₁₁,C₁₂,C₄₄=(126,44,67.7) GPa, Γ frequency 9.02 THz and comparison data attributed there to Nilsson and Nelin. Take a=5.658 Å and internal-strain parameter ζ=.54 as nominal inputs, using the experimental reference column in [Table I and Eq. 4](https://arxiv.org/pdf/2110.11888#page=8) for ζ. These data do not characterize the same cryogenic sample. The held-out rows were visible before formulation. The comparison is a retrospective consistency check.

Put h=a/4. Around a site of sign s=±1 take the four nearest displacements h d with d=s(±1,±1,±1) using positive product inside the parentheses. Write w_d for the neighbor minus center displacement in units h. At each site form A=Σw_d dᵀ/4, t=Σw_d/4, normal strains A_ii and engineering shears γ=(A_yz+A_zy, A_zx+A_xz, A_xy+A_yx). The energy density averaged over sites is the relaxed cubic form plus

    ½ E |t+s ζ γ|²,      E=ρ(h Ω_Γ)²/4.

The relative sublattice displacement at equilibrium under engineering shear is −h ζ γ. Rigid translation and rotation have zero linear strain. The residual shear stiffening is ΔC₄₄=Eζ²=24.9381 GPa, giving clamped 92.6381 GPa. These two numbers depend on the shear calibration. In an electronic polarizable medium use frequency-dependent elastic response if the ground-surface approximation fails.

Use the full position phase on the neighbor in w_d, diagonalize the six-dimensional Hessian and compare the acoustic slopes to the relaxed Christoffel matrix in four directions. The latter pass the 10⁻⁶ check, largely by construction. The Γ point has three zero translations and three optical modes at the calibrated frequency. The finite grid initially included a second zero at (π/2,π/2,π/2) in h units. That is the reciprocal vector (111). The corrected test explicitly requires its three zeros before evaluating the remaining grid.

| Mode in THz | Reference | Initial prediction | Exploratory correction |
|---|---:|---:|---:|
| X transverse acoustic | 2.385 | 4.517 | 2.385 fitted |
| X middle | 7.140 | 7.093 | 6.441 |
| X transverse optical | 8.170 | 8.021 | 7.934 |
| L transverse acoustic | 1.870 | 3.159 | 1.765 |
| L longitudinal acoustic | 6.630 | 6.897 | 6.065 |
| L longitudinal optical | 7.270 | 7.129 | 6.510 |
| L transverse optical | 8.550 | 8.522 | 8.515 |

The largest error is 89.4%. An explicitly post-hoc finite-range correction replaces the squared-frequency matrix D by p(D/Ω_Γ²)²D with g=x(1−x)⁴, p=1−ag+.3(ag)². Since p≥1/6, p(0)=p(1)=1, the zero modes, leading sound and zone-center optical energy survive. The X transverse acoustic row fixes a=7.20395. The largest remaining error is 10.46%, above 5%. Neither version passes. Use a measured dispersion or microscopic dynamical matrix before assigning a width or rate.

## Directional leakage at finite momentum

Ge has no totally symmetric Γ optical mode. Its triplet transforms like the three shears. For an on-shell Fourier matrix element with no external stress flux, conservation replaces T⁰⁰ by k_i k_j Tⁱʲ/ω². In light units v=|k|/ω and n=k/|k|. The effective strain tensor is proportional to δ_ij−v² n_i n_j. Its shear vector is −2v²(n_y n_z,n_z n_x,n_x n_y). The local shear response therefore predicts a summed optical strength per volume

    4 ΔC₄₄ v⁴ (n_x² n_y²+n_y² n_z²+n_z² n_x²).

This is a leading term in a local adiabatic stress expansion. Inversion forbids an odd spatial derivative for this triplet. Higher gradients of the stress can correct the amplitude at order (kh)², also quadratic in v but suppressed by (Ωh/c_light)² in this model. The prediction is directional. In units ΔC₄₄ v⁴ it gives 0, 1, 4/3 and 1 for [100], [110], [111] and [123]. The isotropic mean is 4/5.

Independently use the explicit six modes at q=h Ω_Γ v n/c_light, v=.001. Couple a site-sampled f to local dilation through (C₁₁+2C₁₂) tr A and to the displaced rest mass through the lapse gradient iρ c_light² q. Project the sum onto the optical eigenvectors, divide squared forces by the respective eigenvalues and average over the two sites. This checks the Ward reduction within the chosen discretization. Do not add the shear result to the mass projection a second time. All four angular checks pass. The [100] numerical residual ≈2×10⁻¹⁶ in normalized strength is consistent with zero.

The Ge energy is 37.304 meV. A perfect one-phonon line cannot absorb the nominal 20 or 5.43 meV cold signals. Holding v=.001 in the orientation factor gives mean b/U≈3.75×10⁻⁶ m²/s². Retuning the line and mass to coincide at that speed and using the parent's flat kinetic spectral height gives a comparison scale 2.19×10⁻¹⁶ events/kg year. This requires a nonzero kinetic detuning from rest mass, ideal linewidth, perfect recording and a specified angular distribution. No claim of an observed signal follows.

## Finite faces

For [001] planes, impose uniform lateral strain and let normal displacements vary by plane. Keep stars with both neighbors present. The normal strain in h units is (u_{i+1}−u_{i−1})/2 and the shift (u_{i+1}+u_{i−1})/2−u_i. Endmost surviving star weights are either one or one half. Summing the dilation forces cancels in the interior. Translation is zero. The integrated normal relaxation per unit weighted volume equals (C₁₁+2C₁₂)²/C₁₁. Only the part above a fixed frequency is surface suppressed. In 512 planes at 20 meV the two high-band strengths per nominal volume are .06463 and .07047 GPa, below .90964 and .68223 GPa from the force norm. A high-band integral is not the weight inside the narrow halo line. The nearest ideal modes in these examples miss that line, and several have effectively zero overlap by parity. These terminations do not model actual passivation, a free lateral surface or reconstruction.
