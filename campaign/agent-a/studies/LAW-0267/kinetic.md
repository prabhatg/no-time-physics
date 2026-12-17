# From static degeneracy to emitted particles

[Pulse enclosures](pulse.log) · [Repeated orbits](cycle.log) · [Separated pulse rival](rival/README.md) · [Growth](instability.md)

## Shift fields and one complete pulse

Use the leading oscillator in [instability](instability.md) with N neutral real fields χ and Einstein-frame kinetic term −I² Σ(∂χ)²/2. Set ln I=λ(z−1)/2, z=u². For constant u a rescaling and the corresponding field-space measure cancel the constant Jacobian. The Gaussian determinant then gives no static potential difference. This statement needs the chosen measure. Derivative counterterms, gravitational loops and mixed interactions have not been canceled.

On a short flat excursion, the canonical mode Iχ obeys v″+[k²−V]v=0 with V=I″/I=h′+h², h=(ln I)′ and k in units of m. Count energy only between regions where I is constant, with incoming adiabatic vacuum. The positive and negative frequency amplitudes in the canonical coordinate and scaled original momentum satisfy an interaction system with off-diagonal entries h exp(±2iks), conserving |α|²−|β|²=1. This yields n=|β|²≤sinh²∫|h|=B by integrating the derivative of asinh |β|. In particular a changing canonical normalization alone is no measurement of heat. The endpoint Hamiltonian and a detector matter.

The Schrödinger operator factors as (−∂−h)(∂−h), so there are no negative bound states. The bounded zero solution I is a resonance. Use the real-line [scattering trace hierarchy](https://arxiv.org/abs/2212.03732) for this smooth decaying pulse. Here the transmission probability is 1/(1+n). With Lⱼ=∫₀^∞ kʲ ln(1+n) dk, the first three identities in this normalization are

    L₀=π/2 ∫h²,
    L₂=π/8 ∫(h′²+h⁴),
    L₄=π/32 ∫(h″²+10h²h′²+2h⁶).

One way to check the signs and factors is to expand the logarithmic derivative of the right Jost solution about ik. Equating powers in y′+2iky+y²=V gives integrated coefficients ∫V, −∫V² and ∫(V′²+2V³) at odd orders in (2ik)⁻¹. Match minus this integral to the analytic dispersion expansion for log inverse transmission with real part ln(1+n)/2. Even terms vanish by integration by parts. There is no negative-eigenvalue contribution. Substituting h′+h² and dropping total derivatives gives the expressions above. The analytic scattering identities are inputs, with [Lean](Release.lean) checking the differential polynomials and subsequent moment algebra.

Since ln(1+n)≤n≤B ln(1+n)/ln(1+B), Jensen and Cauchy give

    L₂ √(L₂/L₀) ≤ ∫k³ n dk ≤ [B/ln(1+B)] √(L₂ L₄).

The zero case follows directly. For a lower bound restricted to k≤K subtract L₄/K on the log side. Multiply by N(m/G)⁴/(2π²) for the energy fraction. This controls energy without choosing a spectrum inside the measured moments. Our [two-pulse construction](rival/README.md) gives the same moments but over 65 times the occupancy in one band.

On the full first outward and return separatrix, u′²=P=u⁴(2−u⁴)/16 and h=λu u′. It goes from zero to 2^(1/4) and back in infinite limiting time. ∫|h|=√2 |λ|. Reduce every integral to monomials by using h′=λ(P+uP′/2), with P′ here a u derivative. The integral of uⁿ over s on the two legs is 2^(t+1/2) Beta(t,1/2) with t=(n−1)/4. [Arb](pulse.py) gives 2.85×10⁻¹² to 1.13×10⁻¹¹ for N=λ=1. Achieving .95 in one such pulse requires |λ|≥8.6008 for one species by the upper bound alone. The purely conformal control ln I=r/(√6M) at fixed orientation has upper bound 1.91×10⁻³¹.

For the inherited scales, integrating the first-order Hubble work on this trajectory costs 1.73×10⁻⁹ of G⁴. Cosmic expansion over the infinite tails is not uniformly negligible. The result concerns the specified asymptotic scattering problem. The real return turns around before the origin. A large test-field energy invalidates the assumed pulse and cannot be promoted to actual release. See also [kinetic preheating in other actions](https://arxiv.org/abs/2311.17237) and [mode-amplification bounds](https://arxiv.org/abs/0801.0610).

## A competing history with no fitted burst

Take the dilute formal limit N large with L=Nλ² fixed. The cold two-scalar width is Γ=L m³/(32πf²), from the radial derivative interaction. Write z=Σ cⱼ exp(ijωs) on a nonlinear periodic orbit. At first order β is the Fourier integral of h at 2k. Dividing the squared integral by the observation time gives the positive-frequency comb 2π Σ |λ jω cⱼ/2|² δ(2k−jω). In physical units this gives

    power per volume = L m⁵/(64π) Σ_{j≥1} (jω)⁵ |cⱼ|² = Γ G⁴ e F(e),
    F(e) = (16/e) Σ_{j≥1} (jω)⁵ |cⱼ|².

F tends to one at small amplitude. This continuum approximation assumes phase mixing over the continuum, negligible individual occupations, negligible drift during the formation of a quantum and negligible coherent return. It is a conditional rate model. [Exit](exit/README.md) tests the phase-space demands, including a stimulated alternative. A high number of hidden species would add its own gravitational and thermal costs.

Compute Aⱼ=(8/e)⟨(d^(j/2)z/ds^(j/2))²⟩ for j=2,4,6. Parseval and interpolation give A₄√(A₄/A₂)≤F≤√(A₄ A₆). The pressure function a=1+w=2⟨sin²α⟩ uses the same orbit. With total energy ρ in G⁴ units and expansion n, integrate

    de/dn = −3ae−q eF/√ρ,    dρ/dn=−3ae−(4−ξ)(ρ−e),    q=Γ/H₀.

These equations transfer energy exactly at the fluid level. No initial radiation is imposed. The [code](cycle.py) integrates in log((1−e)/e), from −16 to 26. Outside the central Fourier grid it uses the midpoint of the two moment estimates for F. The log includes both alternative evolutions, harmonics reconstructed from a uniform-time cosine transform, independent quadrature, resolution changes and four starting offsets. The rate bounds are pointwise. The two propagated trajectories are numerical stresses, not certified enclosures. The remaining fraction at the numerical stop is below 10⁻⁸ and is assigned to radiation for the final density conversion.

With ξ=0 and q=2 the extra expansion to ρ=10⁻⁸ is .128805. Thus 32.932956+.128805−33.020397=.04136 passes the ±.1 tolerance. The central match is q=3.399 instead of the dust estimate 1.944. At q=1 the mismatch is .11260 and fails. Changing the −16 start to −14 changes the shift by .0000054. The power and tilt would remain at their unmodulated values for a single-clock adiabatic closure. An independent phase-sensitive width can spoil that assertion.

**Why the fit is insufficient.** The [radial instability](instability.md) contradicts persistence of its homogeneous slow trajectory down to the required density with small perturbations. For a few species the [occupation test](exit/README.md) is also severe. For free hidden radiation the [visibility test](angle/README.md) fails. The fast independent [response](response.md) is a distinct assumption.

The λ=0 null has h=0 and exactly zero β, independently of the expansion approximation within the flat problem. The prior commutator test concerns the field's own fluctuation. It is not a perturbative derivative-coupling prediction for that mode. Neither a large spectral growth rate nor the absence of a cold static force substitutes for an accounting of stress, loss and occupation.
