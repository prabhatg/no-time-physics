# Independent countermodel and two ways the laboratory prediction can fail

**Result.** Ordinary Einstein gravity with a separate 5 meV field can match the target for one fitted coupling even when a free pre-existing condensate fails. This conclusion grants prompt conversion to a visible bath. It leaves unsolved the microscopic exit, dissipation, baryon source and precision perturbations. The extra scalar removes any inference from the cold relic alone to a modified gravitational sector. The force and the halo oscillation require different tests.

## A survival obstruction and a local repair

Use a flat expanding metric, signature −+++, reduced M=2.435×10¹⁸ GeV, G=1500 GeV, U=G⁴, H₀²=U/(3M²), m=5×10⁻¹² GeV. For free D let x=mt, v=D′, h=H/m, E=(D²+v²)/2 and J=E+3hDv/2. With expansion factor R,

    D″ + 3hD′ + D = 0
    I = R³ J
    I′ = 3 R³ h′ Dv/2
    (1−3h/2) E ≤ J ≤ (1+3h/2) E.

For exactly constant h=H₀/m=0.106697, any initial phase with m²E≤U implies m²E_end/U ≤ exp(−3N)(1+3h/2)/(1−3h/2). Even N=10 gives ≤1.293×10⁻¹³ and N=26.076 gives ≤1.467×10⁻³⁴. The calibrated requirement below is 9.151×10⁻¹³. This is a spectator test on prescribed de Sitter, deliberately allowing a generous initial energy. Extending the free solution from release back across inflation is untenable under those assumptions.

Use Einstein-Hilbert gravity and canonical scalars φ,D with

    V = U F(φ)² + m²[D−d F(φ)]²/2
    F = 1 − a²[z + bz²/2 + Cz⁴/4]/(2M²),  z = φ/a
    a = 1.88772118613×10⁻⁹ GeV, b = .0174897780892, C = 8.70407796426×10⁻⁵.

This imports the [previous plateau](../../LAW-0252/primordial/). The visible sector has no direct D coupling. A stationary plateau has D=dF with vanishing extra energy, yet its rapid fall releases the displacement. Set p=dz/d(H₀t)=.994219137579 at z=0, D=d, D′=0. With ε=m²d²/(2U), y=D/d, g=1+bz+Cz³,

    dp/d(H₀t) = 3[(F−ε(y−F))g − (H/H₀)p]
    y″ = F−y−3hy′
    H²/H₀² = F²+(ap/M)²/6+ε[(y−F)²+y′²].

Numerical evolution in log(1+z) to the first F=0 gives N=26.076086, y indistinguishable from 1 for abundance purposes, y′≈−5×10⁻¹³ and kinetic fraction K≈.99999999998. The code tracks y−1 separately. The last digits of K do not resolve a 10⁻¹² energy budget by subtraction. D energy is calculated directly. We conditionally thermalize KU at this event and eliminate φ in the ensuing free approximation, carrying both D data forward. This matching prescription leaves open the heating history and backreaction. A common long-wavelength shift of the initial trajectory only translates the event. Any independent fluctuation of d gives S≈2δd/d on a uniform radiation slice. For the scale-invariant uncorrelated [Planck benchmark](https://arxiv.org/abs/1807.06211) β_iso<.038, Pζ=2.1×10⁻⁹, rms δd/d per log k must be below 4.56×10⁻⁶. A constant d has no such fluctuation. Excited D modes, a fluctuating conversion efficiency and the full mode transfer need separate calculations.

At fixed D the true minimum is F*=εy/(1+ε), giving m_eff²=m²/(1+ε). Near vacuum the kinetic correction (ε/[(1+ε)d F_φ])²≈2×10⁻³⁷, off-diagonal mass squared magnitude 5.16×10⁻¹⁷ GeV² and leading mixing angle 4.44×10⁻¹⁹ use |F_φ|=3.38844×10⁻⁶ GeV⁻¹. The mass determinant is positive. These estimates justify neglecting static shifts here. Residual φ oscillations, conversion to D quanta or further heat can overturn the comparison. A cutoff tadpole stress |δD|/d≈Λ²|F_φφ|/(32π²), |F_φφ|≈12/φ_vac², gives 6.14×10⁻⁸ at Λ=G and .038 at Λ=φ_vac≈1.18×10⁶ GeV. This estimates the contraction of the quadratic φ term alone. No solution to plateau radiative stability follows.

## Yield and a pressure-independent bound through QCD

Evolve ρ′=−h(4ρ−Θ), h²=(ρ+m²E)/(3M²m²), with the [inherited equilibrium trace](../eos/) Θ and conserved entropy R³s, R=1 at release. Normalize m²I/s_initial by .4374643 eV. One amplitude rescaling in the central calculation sets d=608793474349 GeV, d/M≈2.50018×10⁻⁷. This **fits** the cold density. Changing d by ±10% gives .81 or 1.21 times target. At x=1200 after release the central bath has cooled from 619.17 to 39.81 GeV. The central normalized action is 1.00000000013 and the two coherent pressure changes give 1.002153 and .997876. Halving the maximum free step .20 to .10 changes these by less than 3×10⁻¹¹. The fall uses the same .10 cap both times. Conditional nominal cold/plasma energy ratios at 155 and 5 MeV are 3.53×10⁻⁹ and 1.17×10⁻⁷.

For any subsequent 0≤h≤h₀<2/3 with h′≤0, the norm identity gives |(log I)′|≤−(3/2)h′/(1−3h/2). Integrating from the numerical endpoint gives I/I₀ between (1−3h₀/2)/(1−3h/2) and its reciprocal. Since (1−3h/2)(1+3h/2)≤1,

    (1−3h₀/2) I₀ ≤ R³ E ≤ I₀/(1−3h₀/2).

Thus the post-integration uncertainty in energy per entropy is bounded even across QCD regardless of its detailed equilibrium pressure. Combined numerical and analytic range [.99724,1.00279] passes the frozen 1% test for these three trajectories. This bound requires free D, monotone H and conserved comoving entropy. It has no jurisdiction over the earlier hypothetical heating jump.

## Vacuum matching can switch off the force

In the parent model set q=χ/M, A=exp(βq+Bq²/2), β²=1/6. Matter coupled exclusively through A²g with a covariant regulator defined in that metric contributes a local zero-derivative term proportional to √−g A⁴. Its matching counterterm has the same dependence. One tiny combined Jordan vacuum coefficient J_v then also suppresses the corresponding tadpole and mass. See [Hui and Nicolis](https://arxiv.org/abs/1009.2520) for the scope of matter-sector universality. This argument omits gravitational and scalar loops and independent matching operators.

An independent Einstein constant can instead match the total vacuum energy while leaving J_v large. For V=m²M²q²/2+J_v A⁴+Λ_E, the relative origin curvature shift is J_v(4B+16β²)/(M²m²). For J_v>0 convexity gives a unique minimum and

    y_c = (β+Bq_min)/β = 1/(1+4B J_v A_min⁴/(M²m²))
    exp(−2β²/B) ≤ A_min⁴ ≤ 1
    α_eff = 2 β² y_c².

At B=10⁹ the unit shift threshold is 37058 GeV⁴ and 1% costs 371 GeV⁴. A matched 3×10⁻⁴⁷ GeV⁴ is harmless. Stressing independent J_v=L⁴/(64π²) at L=173 and 1500 GeV gives origin shifts 38.27 and 216276, and vacuum strengths ≈2.16×10⁻⁴ and 7.13×10⁻¹². The physical curvature also changes at that minimum, by relative amount J_v A_min⁴(4B+16β² y_c²)/(M²m²). Neither bare range nor relic then transfers unchanged. These are coefficient stresses, without an assertion of unavoidable finite loop size or sign. The contact scale M/√B≥7.70×10¹³ GeV gives no simple tree obstruction at G. Its largeness alone cannot protect relevant operators.

## Two separate measurements

The minimal rival has no direct Yukawa force. Mixing with an inflaton of scalar charge ∂φ log m_visible induces effective charge ≈(1.08 GeV)∂φ log m_visible, so a portal requires a new check even with tiny mixing. The matched parent predicts unscreened α=1/3 at range ℏc/m≈39.47 μm. A static pole fixes the squared charge norm. A degenerate pair with the same norm and an orthogonal coherent halo excitation has identical static force and zero linear halo line. In two real dimensions the squared projection plus squared determinant equals the product of squared norms. Allowing a second pole at exactly the same mass is a tuned counterexample.

For an illustrative single pole at .4 GeV/cm³, q_amp=√(2ρ)/(mM)≈2.04×10⁻²⁸. In a homogeneous conformal wave and for free endpoints separated by coordinate L, the emitter clock measures round-trip phase ω_laser ∫ A(η)dη over 2L. To first order the oscillatory amplitude is 2ω_laser β q_amp |sin(mL)|/m. An equal-arm difference cancels it. A round trip peaks at 61.99 μm and vanishes at 123.98 μm in the homogeneous limit. At speed 10⁻³ c the spatial phase variation across a peak arm is of order .002. For 1550 nm, 1 W, one year, ideal coherent 1/√N phase noise 6.37×10⁻¹⁴ exceeds peak 2.66×10⁻²⁶ by 2.40×10¹², even granting known phase and unlimited readout bandwidth. This is a synthetic sensitivity estimate. Finite coherence and apparatus dynamics require separate modelling. Neither counted cycles nor echoes select the absolute clock calibration or the background separation. A fundamental metric remains possible.

## Verification limits

Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent dependencies and sibling eos files. Protocol and extension hashes precede scoring. Twelve Lean theorems prove algebraic identities and inequalities, including the differentiated action after substitution. The calculus integration is given above. Z3 checks six unsatisfiable challenges and three satisfiable controls. Arb at 128 and 192 bits encloses explicit scalar evaluations for the supplied decimal inputs and tests the printed endpoint box. No ODE enclosure, empirical likelihood or independent abundance prediction is claimed.

### Independent review ledger

The internal rival reviewer received the parent action, parameter ranges and abundance target, used the shared bath and inherited plateau, and implemented separate scalar evolution. This review is independent of the parent trajectory solver, with shared inputs as specified above. No additional experimental observations entered. The extension preceding scoring proposed the shifting minimum. Its coefficient was then fitted. The plateaus, source arrangement, phase idealization and entropy ledger must be supplied externally.

| Challenge | Witness or test | Disposition |
|---|---|---|
| Free field present all along | Any phase at N=10 on de Sitter, [Arb](check.log) | Excluded under initial cap |
| One fitted shift survives | [Pivot and plasma](rival.log) | Scope-limiting counterexample conditional on release |
| Constant matching fixes derivatives | J_v=1 and Λ_E=−1 at q=0, or adjust Λ_E at shifted minimum | False with two sources. Open UV matching |
| Static pole implies wave | Charge (3/5,4/5), occupation (4/5,−3/5) | False for degenerate fields |
| Cycle count sets duration | Frequency and interval (1,1) and (2,1/2) give one cycle | Requires a calibrated reference. Echo length additionally requires propagation and common endpoint geometry |
| Exit, coherent conversion, hot modes and portal | Missing matter action and mode calculation | Open |

These explicit real witnesses implement the three satisfiable controls in [check.py](check.py). The most direct remaining discriminator for the matched minimal comparison is a Yukawa exclusion below 1/3 at 39.47 μm or a detected residual with calibrated shape there. A detected pole would still leave the occupation test open.
