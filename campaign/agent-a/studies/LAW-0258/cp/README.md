# Scalar force, axial spin and an EDM vulnerability

[Design](plan.md) · [Alignment extension](alignment.md) · [Checks](stress.py) · [Balls and witnesses](stress.log) · [Lean](Spin.lean) · [Axioms](Spin.log)

**A spin phase and a scalar impulse can test the same field without knowing the source density or the exposure time.** The scalar pole alone does not specify that test. The ordinary CP reflection that would protect a vacuum angle also forbids the assumed linear monopole there.

## A laboratory consistency relation

Use θ=a/f, ε=βf/M=2.53419×10⁻¹⁰, ln A=ε sin θ and aligned sectors at θ=0. Assume small signals, canonically normalized a, cold point probes, a quasistatic unpolarized source and axial interaction C_N ∂μθ N̄γμγ₅N/2. For the [hadronic KSVZ benchmark, Eqs. 50–52](https://arxiv.org/pdf/1511.02867), take C_p=−.47±.03, C_n=−.02±.03. These coefficients require a specific UV matching. In the nonrelativistic limit the spin Hamiltonian is −ℏc C_N σ·∇θ/2. Along a fixed axis, let Ω be the signed upper-spin minus lower-spin energy divided by ℏ. The extra acceleration is g_a=−c² ε ∂ₓθ. Subtract ordinary gravity, magnetic fields and reference response. Then

    Ω_N = −c C_N ∂ₓθ,
    ΔΦ_N = (C_N/ε) ∫g_a dt/c,
    λ c (Ω_p−Ω_n)/g_a = (C_p−C_n) ℏc M/(β√(2χ)).

The second line works for matched spatial and temporal kernels and any common modulation, using radians. The last line eliminates f using the two-sector mass. It gives −65.70 km centrally, bracketed by −75.48 and −56.19 km with the input boxes. This length is a ratio times the pole range. Kinematic spin terms involving a time derivative of θ, screening, a second field, unequal trajectories, magnetic backgrounds and spin-dependent binding can invalidate the mapping.

Use the [previous slab](../../LAW-0257/nuclear/README.md) at fixed sampling position with point probes. The additional acceleration magnitude is (2πGρλ/3) exp(−d/λ) [1−exp(−t/λ)] = 2.284×10⁻¹¹ m/s² centrally at λ=36.999 μm. Orient positive toward the source. Ω_p lies between −1.557 and −1.270 in 10⁻¹⁰ rad/s. Ω_n can vanish. Over 1000 s the central normalized impulse is 7.62×10⁻¹⁷ and the proton phase −1.413×10⁻⁷ rad. Even ideal independent coherent spins require about 5×10¹³ samples for unit signal-to-noise at that phase. A freely falling probe would drift 11 μm from this attraction alone. Integrate the calibrated holding force or sample both responses on a shared trajectory. An unmatched gap of .372 μm already changes one amplitude by 1%. These are design targets.

The [PSI ultracold neutron test](https://arxiv.org/abs/2303.18081) gives |g_s g_p| λ² below 8.3×10⁻²⁸ m² at 95% in this range. Using g_s≈βm_p/M per unpolarized nucleon, g_p=C_n m_n/f for the polarized neutron, the product with λ² is below 7.5×10⁻³⁹ m² in our boxes. The gap exceeds 10¹¹. This is not a bound on the proton phase.

**Calibrated rivals.** A common unknown axial shift cancels from C_p−C_n. A magnetic field does not cancel in that difference. The magnetic rejection combination Ω_p+1.46 Ω_n (rounded free gyromagnetic ratio) instead admits a common shift 208/1025 that nulls it. More strongly, leading shifts (.88u−.39v, .88v−.39u) from independent up and down derivative coefficients u=86/127, v=41/127 cancel both central spin couplings. At this order the scalar and susceptibility inputs stay fixed. These are EFT witnesses. A UV realization and running of the complete current require additional matching.

## The CP problem

Ordinary CP acting inside the visible sector reverses θ at the aligned vacuum. Invariance of its metric factor requires A′(0)=0. A phase coupling proportional to sin θ violates that premise. Sector-exchanging discrete transformations need a separate analysis. A vanishing vacuum angle is possible at tree level even with this explicit breaking. An axion-mediated monopole-dipole force is then a CP test independent of the usual vacuum displacement. See [CP-violating axion review](https://arxiv.org/abs/2312.17310).

For equal cosine amplitudes and angles θ+D, θ, subtract the true minimum in Jordan units. The sum reduces to a cosine of θ+D/2 with coefficient 2χ cos(D/2). A residual D=10⁻⁸ leaves visible angle 5×10⁻⁹ despite changing the Einstein-frame pole by less than 9×10⁻¹⁸ fractionally at fixed M and f. The [PSI neutron EDM limit](https://www.psi.ch/en/nedm) is 1.8×10⁻²⁶ e cm. Use a conventional 10⁻¹⁰ angle screen and a tighter 10⁻¹¹ stress motivated by a [recent lattice preprint](https://arxiv.org/abs/2608.22587). These assume no cancellation with other CP contributions. We do not calculate all EDM operators.

A leftover Jordan vacuum term J times A⁴ gives slope 4εJ. With independent odd slope h, θ shifts by −(4εJ+h)/(2χ) to first order at D=0. Individually the 10⁻¹⁰ budget permits |J|≈6.41×10⁻⁶ GeV⁴ or |h|≈6.50×10⁻¹⁵ GeV⁴. A common covariant Jordan subtraction cancels the entire A⁴ term. Counting a separate unsuppressed matter tadpole after this cancellation would be erroneous. The independent anomalous phase operator remains vulnerable.

## Does D vanish at the positive vacuum after matching?

For the parent's visible D=.005(1−y⁷), fix the renormalized mean y=1. A Gaussian contraction with variance d gives

    ⟨D⟩=−.005 (21d+105d²+105d³),
    d=[Λ²−mI² ln(1+Λ²/mI²)]/(16π²v²).

This tests Wilsonian matching of the local anomalous vertex before confinement. At Λ=1500 GeV it gives |θ_visible|≈5.365×10⁻¹⁰, requiring about 1.86% residual alignment for the tighter screen. The 10⁻¹⁰ and 10⁻¹¹ crossings occur near 648 and 206 GeV. The control d=mI²/(16π²v²) instead gives 2.77×10⁻¹⁴. If the bare root is held fixed, the mean-field displacement from the even potential is −(288/64)d, changing 21d to −10.5d at leading order. Neither convention gives a scheme-independent exclusion. Renormalized counterterms can impose D=0 at the physical root.

An alternative replaces y⁷ by Re(y+iY)⁷. Independent Gaussian fluctuations of variances u,v about (1,0) produce the same polynomial in u−v, so isotropic matching cancels all these contractions. This adds a field and an equality requiring protection. Neither the inflaton potential nor the interactions automatically maintain it. Splitting the variances restores the EDM diagnostic.

## Stellar and clock checks

The [isolated neutron star cooling study](https://arxiv.org/abs/2111.09892) gives 16 meV at 95% for a standard KSVZ axion. Compare at equal f and visible axial coupling. The relevant one-sector equivalent is 3.77 meV, a factor 4.24 below that benchmark. This presumes negligible extra stellar channels. A dilute nucleon mass shift −D_N θ²/2 with D_N≈σ_N z/(1+z)², σ_N=.050 GeV and z=.48, would change the restoring curvature to 2χ−nD_N. Extrapolating linearly suggests zero near .77 fm⁻³, outside reliable dilute matching. Interactions can change the sign. See [dense-matter caveats](https://arxiv.org/abs/2410.21590). A residual 10⁻¹⁰ angle alone would change the scalar nucleon charge by about .46% in this approximation.

For a harmonic local halo carrying .4 GeV/cm³, θ amplitude √(ρ/χ)≈3.08×10⁻¹⁹. A universal clock modulation 7.79×10⁻²⁹ cancels locally in ideal ratios. An illustrative molecular vibrational to electronic ratio scaling as √(m_e/m_p) acquires a second harmonic D_N θ_amp²/(8m_p)≈1.38×10⁻⁴⁰ and, at the 10⁻¹⁰ offset, a first harmonic ≈1.80×10⁻³¹. The fundamental period is .775 ps. These are quasi-static parameter responses. No THz interrogation transfer is established. Duration and distance both use metric inputs. A phase-to-impulse ratio can be recorded without an absolute time standard. A fundamental metric twin survives.

Run bash replay.sh or bash replay.sh --skip-lean. Nineteen Lean implications, seven Z3 exclusions, five witnesses and Arb at 128/192 bits check algebra and printed inputs. The matching and source integrals are analytical. No empirical likelihood. Interval boxes are sensitivity stresses.
