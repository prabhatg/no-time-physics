# Does infrared attraction rescue a split cone?

**Independent physical audit.** The shared inputs were the Wilson candidate, the previous nominal speed ratio and B's question. No loop results from the new calculation were required. [Design](design.md) · [Arb and Z3](flow.py) · [Output](flow.log) · [Lean](Ratio.lean)

## What one merger measures

[GW170817/GRB 170817A §4.1](https://arxiv.org/abs/1710.05834) uses a 1.74 ± .05 s arrival lag, a conservative 26 Mpc distance and emission lags between 0 and 10 s. The resulting approximate interval for d=(v_GW−v_EM)/v_EM is [−3×10⁻¹⁵,+7×10⁻¹⁶]. Source timing assumptions matter. This constrains propagation along the observed path in the two observed bands. Use it here for isotropic, essentially dispersionless group speeds after freeze-out. A running coupling at a renormalization scale still needs an on-shell propagation calculation.

[LAW-0279](../../LAW-0279/deformation.md) gave a **nominal** R=c_EM/c_grav=1.2941929 in one direction. If directly identified with today's isotropic speeds, d=1/R−1=−.227318. The magnitude is 7.58×10¹³ times the relevant lower-limit magnitude. Equivalently, for constant speeds the GW propagation time exceeds the photon time by .2941929 times the photon travel time. This is incompatible with a seconds-scale lag. The factor is a scale comparison, with no Gaussian significance attached. Physical poles and this identification have not been established.

## What a successful running law would need

[Collins et al.](https://arxiv.org/abs/gr-qc/0403053) explain how preferred-frame effects can enter low-dimension coefficients. [Chadha and Nielsen](https://doi.org/10.1016/0550-3213(83)90081-0) find infrared attraction in noncovariant electrodynamics. [Anber and Donoghue §7, Eqs. 51–55](https://arxiv.org/abs/1102.0789) discuss near-equality flows with logarithmic damping and faster alternatives. None of these specifies a graviton beta function for this candidate. We adopt the functional form as a stress test, extending it by assumption to a large initial difference.

Write η=R−1, x=ln(U/μ), U=10¹⁹ GeV imposed. For any positive differentiable η with γ=−d ln η/dx, the merger bound requires

    ∫γ dx ≥ ln[η(0)(1−u)/u] = 32.21664450… ,    u=3×10⁻¹⁵.

This uses d=−η/(1+η), no small-η expansion of the conversion. For γ=p a/(1+a x), η=η(0)/(1+a x)^p. The reference uses p=.4 and a=1/ln 2, equivalent to taking b=1 and Λ/U=2 in their Eq. 55. The strongest damping in the deliberately broad 0≤p≤4, 0≤a≤2 rectangle is at the upper corner. Stop running sharply at each indicated scale. Power-law control uses γ=.8 until that stop.

| Freeze assumption | x | η reference | η best logarithmic | Minimum constant γ | η at γ=.8 |
|---|---:|---:|---:|---:|---:|
| Wilson rest energy, μ/U=ln(5/4) | 1.500 | .186 | .001149 | 21.48 | .0886 |
| 100 GeV | 39.14 | .0582 | 7.44×10⁻⁹ | .823 | 7.39×10⁻¹⁵ |
| .511 MeV | 51.33 | .0523 | 2.55×10⁻⁹ | .628 | 4.32×10⁻¹⁹ |
| 4×10⁻²² GeV | 93.02 | .0413 | 2.40×10⁻¹⁰ | .346 | 1.41×10⁻³³ |

The Wilson row uses a hypothetical initial split and U=1/spacing. The last row grants an exceptionally long running range down to roughly a 100 Hz graviton energy. It is a damping budget only. A gamma ray and GW do not have this same energy. Even allowing that entire range fails throughout the logarithmic rectangle. At the electron threshold the initial split would have to be ≤3.464×10⁻⁷ for the fastest logarithmic control. Strong constant attraction can evade the bound if maintained long enough. We have no mechanism for that strength here. Threshold corrections, multiple channels, cancellations and sign-changing flows need their own tests.

**Certified scope.** Arb bounds the solution and horizons. For x≤94 the damping divisor is ≤189⁴ by monotonicity. Lean proves the sign, inversion and resulting rational exclusion. Z3 checks this box independently, including controls at η=0 and an initial 10⁻⁷ with divisor 189⁴. That latter point satisfies the observational interval by direct substitution.

## Which predictions could distinguish the mechanisms?

For the new isotropic Wilson determinant an exact exchange of axes 3 and 4 fixes the two Euclidean axis slopes of A₁ and separately of h₁₂ at the same external momentum magnitude, provided the integration and boundary conditions respect the exchange. The transfer limit requires all axes infinite for this statement. If both ratios of spatial to temporal coefficients equal r, their quotient is exactly one (Lean, Cone.axes). This identity allows each overall coefficient to vary independently with scale. Physical limiting speeds additionally require a healthy continuation and massless poles. Rotating an axis into a diagonal is outside this symmetry. See the [tensor challenge](../rivals/README.md).

A phenomenological cubic rival η(n)=(1−Σᵢ nᵢ⁴)/10 for a unit propagation direction n matches exact equality on an axis but gives 1/15 along a body diagonal. Z3 checks both limits using squared direction cosines. This extra anisotropy and chosen orientation merely illustrate single-direction blindness. A series of GW and electromagnetic coincidences across sky directions and distances could separate a direction-dependent travel delay from intrinsic emission lag. Photon cavity rotations constrain material versus photon anisotropy only after identifying the material dynamics. Polarimetry needs photon birefringence. Neither is automatically a test of a tensor response. No absolute clock or distance emerges from the imposed threshold or the merger timing.
