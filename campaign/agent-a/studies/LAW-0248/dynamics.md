# One stress tensor through inflation, reheating and cooling

[Source](flow.py) · [Thermal inputs](plasma.csv) · [Parameters and scores](scan.log) · [Events](events.csv) · [Sampled path](path.csv) · [Late solver](propagate.cpp) · [Transport](continue.py) · [Late log](tail.log) · [Algebra](Exit.lean) · [Arb and Z3](certify.py)

## Model and units

Adopt flat expanding 3+1 Jordan FLRW, signature (−+++), c=ℏ=k_B=1, and the action density divided by √−g

    M²[R+R²/(6m²)]/2 − (∂φ)²/2 − A(1−φ²/(4M²))² + L_bath + L_int.

M=2.435×10¹⁸ GeV, A=(1500 GeV)⁴, H₀=√(A/3)/M=.533486 meV. Assume one bath rest frame, zero chemical potentials and instantaneous equilibration. There is no fitted thermalization delay. Model the unknown interaction by local friction Γ(q)=y²q²√6 H₀/(8π), y=2, with the same energy entering the bath. The field curvature at its minimum is 6H₀². This form borrows a two-body rate. The [threshold test](triggers/README.md) rejects the direct Yukawa interpretation by over 10⁶³ in maximal rate. A microscopic open-system derivation, including noise and finite-temperature blocking, remains absent. This is an effective initial-value problem. A local action for the conservative part cannot justify this dissipation by itself.

Write x=mt_J, N=ln a, h=H_J/m, u=H₀/m, C₀=3M²m², q=φ/(2M), l=q′, g=Γ/m. A prime denotes d/dx. Let U=u²(1−q²)², K=2l²/3, b=ρ_b/C₀, F=(ρ_b−3P_b)/C₀, Y=R/(3m²), V=Y′. The metric equations, canonical field and thermal energy balance give

    q′=l,  l′=3u²q(1−q²)−(3h+g)l,  b′=2gK−h(4b−F),
    Y′=V,  V′=4U−2K+F−Y−3hV,  (1+Y)h²+hV=b+K+U+Y²/4,
    N′=h,  h′=Y/2−2h²,  T(sa³)′=2 C₀ a³ g K.

Take the positive constraint root. The signed kinetic contribution is essential. [Lean](Exit.log) verifies the trace, preservation of the constraint, total conservation, entropy identity and sign given the first law. It also checks the section h′+h²=0. No entropy production follows merely from crossing an equilibrium trace feature. The same state fixes the source, damping and expansion. Neither curvature nor the bath was treated as a prescribed function of proper time.

Start at a=1, b=0, q=10⁻¹⁶, l=u q(√21−3)/2, Y=4u² and V=0. The seed selects a classical growing branch, not a stochastic origin. Zero seed stays put. Use log q and expm1 for the field equation to resolve both the tiny seed and approach to the minimum. The [pilot](pilot.log) used q directly and loses resolution near q=1. At the rolling section q=.1→.9 the width is 28.303/m or 2.578 e-folds. The first downward acceleration crossing occurs at x=433.203, N=45.9772, q=.69625. There are transient later accelerations from oscillations. The event finder uses the first crossing in q<.95. The roll and damping set the width. Doubling the seed moves the exit by −.876 e-folds with negligible change in yield. A shared displacement along an orbit preserves subsequent physics on equal-bath sections.

## Thermal matching and numerical controls

Use [D’Onofrio and Rummukainen](https://arxiv.org/abs/1508.07161) susceptibility data at 140–170 GeV reconstructed by [heat.py](heat.py) and [Saikawa and Shirai](https://arxiv.org/abs/1803.01038) above, as in [LAW-0247](../LAW-0247/pressure.md). The [hot table](sm.csv) supplies e=ρ/T⁴ and w. Smoothly replace the endpoint tangent of f=(ρ−3P)/T⁴ by e(1−3w) across .12 log units. Integrate dp/d ln T=f, p=P/T⁴. The old 140 GeV tangent extending down to the cold endpoint is removed.

Below 140 GeV use [Appendix C coefficients](gstar.csv) a,b₁,c,d evaluated in ln(T/GeV) for T≥.12 GeV. Start with f=(π²/30)(a/b₁)4c/(c+d). Join to the EW endpoint and slope over 80–140 GeV with a quintic smoothstep. Freeze the raw expression at .12 and taper it to zero over .03–.12 GeV. Below .03 use 10.75 ideal degrees of freedom. Add k times a smooth broad window, rising from .08 to .32 and falling from 20 to 80 GeV, with k=.25671847 fixed by the pressure difference between the two endpoints. This phenomenological correction is significant. It enforces thermodynamic consistency of the chosen interpolation, without establishing a lattice uncertainty band. Both passages use the same single-valued F(b) and T(b). The correction, low-temperature taper and endpoints are supplied. Early bath temperatures below 5 MeV use F=0. The effective temperature on heating assumes immediate equilibrium even at tiny injection. There is no calculated neutron or neutrino transport.

Numerical DOP853 evolves both fields until x=3400. At the two 170 GeV events x=431.130 and 487.677. The ratio of field to bath energy falls from 91.49 to .18137. The bath briefly reheats again near 235 GeV. At the final numerical section T=25.73 GeV the rolling field energy fraction is below 10⁻⁴⁰ for both reference integrations. We neglect that residual sector thereafter. Its phase and the bath are never used to initialize a new scalaron. [Fixed-step DOP853](propagate.cpp) continues b,Y,V to the first step at or below 1 GeV, using the exact same spline coefficients and constraint. The phase at different step endpoints should differ. Compare the energy at each actual T. Halving the initial maximum step .22→.11 and reducing the late step .32→.22 changes the yield by 3.49×10⁻⁶ relatively. The late integration spans about 360,000 cycles. The complete trajectory is numerical, including the neglect of the residual inflaton. Independent interval propagation over this entire span has not been done.

| Change | Peak GeV | Field/bath at 170 cooling | S_final/S₁₇₀ | Yield / target at x=3400 |
|---|---:|---:|---:|---:|
| 5 meV reference | 265.97 | .18137 | 1.15532 | 6.402×10⁶ |
| 4 meV, same physical Γ | 265.15 | .18560 | 1.15801 | 2.932×10⁸ |
| 4 meV, fixed Γ/m | 253.53 | .37974 | 1.31625 | 3.825×10⁸ |
| 6 meV, same physical Γ | 266.34 | .17992 | 1.15444 | 1.312×10⁵ |
| 6 meV, fixed Γ/m | 275.81 | .09503 | 1.08331 | 8.807×10⁴ |
| 5 meV, double Γ | 300.60 | .01411 | 1.01169 | 1.183×10⁶ |

The coherent + and − pressure tests vary the EW heat capacity and hot w band in the sense of increased and decreased trace together. They give 6.391 and 6.413 million. Doubling the matching width gives 6.403 million. The lower variation allows negative f at unused high temperatures. This is a sensitivity test. The family has no measured covariance. No grid point is a confidence region. The mass scan still misses by orders of magnitude. Only the reference and its refinement are followed to 1 GeV.

## Through QCD without a phase reset

Here is a stronger version of [LAW-0244's bound](../LAW-0244/late/README.md) allowing larger matter fractions and either trace sign. Reset only the **normalization of a** to one at the 1 GeV section. Assume conserved bath, |F|≤b and |dF/db|≤2. Then b_N=F−4b≤−3b. [Arb](certify.log) checks Bernstein controls on 15,552 segments of the binary64 spline below 1.01 GeV. The ratio of the two transported densities uses conserved equilibrium entropy. The proof bounds a wave norm, independently of an entropy calibration.

Put p=Y−F, L²=p²+V², E=L²+3hpV−p³/2−3Fp²/4, Q=a^(3/2)√E, S=max(√b_initial,Q_initial), z=S a^(−3/2). For S≤10⁻⁵ the bound is |ΔQ|≤40S². Indeed, on L≤.001 and Q≤2S, the positive root has h≤2(z+L). Then .99L²≤E≤1.01L², so L≤2.03z, h≤6.1z. Differentiate with the [Lean identity](Tail.lean) to obtain

    E′+3hE = −(2p+3hV−3p²/4−3Fp/2)F′ −6h²pV−3hp³/2−9hFp²/4,
    |Q_N| ≤ 1.1 a^(3/2) |F_N| + 25z Q.

The norm inequality applies almost everywhere by local Lipschitz continuity on this branch. Integrating by parts yields ∫a^(3/2)|F_N|dN ≤ 2b_initial + 3∫a^(3/2)b dN ≤4S². The second integral costs at most 100S²/3. This improves both bootstrap bounds strictly. The small initial branch is verified numerically. [Lean](Exit.lean) and [Z3](certify.py) check the indicated algebraic steps. The integration, branch continuation and interpretation of the late norm are analytical.

At the refined endpoint S=2.2394×10⁻⁷, Q=2.7132×10⁻⁸. Conditional on S≤2.24×10⁻⁷ and Q≥2.71×10⁻⁸ the amplitude budget is below .000075. C₀Q²/(4s_initial) gives the asymptotic cold energy per entropy when the forced terms die away. Using .4374643 eV as the comparator gives 6,401,937 targets. [Late log](tail.log) gives the transported energy ratios including .02261 at 155 MeV and .74683 at 5 MeV. These are oscillation-averaged proxies, with drift bounds only. The exact instantaneous expansion oscillates. A late bath with entropy release, rapid nonthermal stress or scalar decay changes the premises.
