# Can a positive stress cut count real vacuum events?

[Forecast](plan.md) · [Measure and integral proofs](Boost.lean) · [Intervals](band.log) · [Solver](guards.log) · [Replay](replay.sh)

**Independent physical challenge.** A stationary Lorentz-invariant event process with finite intensity in Minkowski vacuum cannot give each event a nonzero future-directed four-momentum covariantly. This excludes interpreting the positive stress spectrum as a population of real outgoing vacuum pairs, even before asking about normalizations. It allows unmarked Poisson events, virtual cuts, and records in a specified detector frame. It does not exclude scalar intensities postulated as functions of spectral integrals. An actual passive shear probe in the example below fails to measure the proposed intensity.

## A finite-measure obstruction

Assume the first intensity measure of events with momentum marks factors as invariant four-volume times a finite measure μ over marks. Translation invariance and local finiteness of the mean give this form by uniqueness of translation-invariant measure for each mark set. First moments of the event count suffice. No independence between events or finite mean energy is needed. Lorentz covariance in a Lorentz-invariant state makes μ invariant under the momentum transformation. The spacetime window may transform along with the sample.

**Proved in Lean.** Let x=E+p_z≥0. One longitudinal boost acts by x→2x. Invariance forces equal integrals of 1/(1+x) and 1/(1+2x). Their difference is nonnegative and is positive wherever x>0. Thus x=0 almost everywhere. Applying the inverse boost to E−p_z gives E=p_z=0 almost everywhere. See Cut.obsInt, Cut.null_component and Cut.rest. For a future-causal mark all spatial components then vanish by the cone condition. A future timelike pair is already excluded by the first component. A compact invariant-mass band leaves these boosts unrestricted. This generalizes to randomized covariant mark assignments with the same invariant marginal. Zero momentum is an allowed null. A supplied rest frame permits nonzero marks and breaks this premise.

## A common matter action and the positive cut

**Analytical field derivation with Z3 Ward checks.** Take one complex scalar of mass m=1/2 with signature (+−−−), ℏ=c=1, and action

    ∫ d⁴x √|g| [g^μν (D_μ φ)* D_ν φ − m² |φ|²],    D_μ=∂_μ+i e A_μ.

Vary the background fields and then set g flat and A=0. Use vacuum-subtracted operators. For on-shell particle and antiparticle p,q, the current and stress matrix elements, up to overall signs and external-state factors, are

    e(p−q)^μ,    p^μ q^ν + q^μ p^ν − g^μν(p·q+m²).

Both contractions with p+q vanish. [Z3](guards.py) checks the identities and permits a failure when the metric term is dropped. This is a free cut calculation, with no claim of an interacting completion.

In a large periodic volume use zero total spatial momentum, ω=√(p²+m²), E=2ω, β=√(1−4m²/E²), and single-particle field factors 1/√(2ωV). For the spatial integral of T_xy the absolute pair amplitude is |2p_x p_y|/(2ω). Use a density per unit volume per unit E with the delta normalized to integral one. No identical-particle factor occurs. Angular averages of p_x² and p_x² p_y² are p²/3 and p⁴/15 by spherical integration. Thus

    S_xy(E)=∫ d³p/(2π)³ (p_x p_y/ω)² δ(E−2ω)=E⁴β⁵/(960π²),
    S_x(E)=∫ d³p/(2π)³ (e p_x/ω)² δ(E−2ω)=e²E²β³/(48π²).

These positive transition weights are available to external perturbations. A delta at E=0 from a static source has no support on this band. Constant vacuum counterterms do not change the pair matrix elements. For t=E² accept 1≤E≤2. The [parent scalar convention](../../LAW-0213/species/README.md) gives dS=β⁵ dt/30 per complex scalar and

    dρ=t dS=E³β⁵ dE/15=(64π²/E) S_xy(E) dE.

The band is a filter on accepted final states. A source need not respect that filter on its other channels. The same action fixes both exponents. No step converts the positive weight into an event rate without specifying the probe or a separate postulate.

## What the shear detector counts

Couple λ χ_T(τ) M(τ) ∫d³x T_xy with unit probe transition matrix element and gap g in the direction counted. For g=0 one can instead drive the shear classically. Choose χ_T=exp(−τ²/(2T²)). The leading response coefficient per volume, divided by λ² and exposure ∫χ_T²dτ=√π T, is

    R(T,g)=∫₁² S_xy(E) 2√π T exp[−T²(E+g)²] dE.

This follows by squaring the time integral of the first-order transition amplitude. Take the weak-coupling coefficient before any large-volume or long-time limit. Higher orders, depletion and finite apparatus corrections are uncontrolled. A shared spatial probe requires synchronization and a frame. A spatially homogeneous external source or an extensive transition coefficient is an idealization. It cannot be sampled as an autonomous local density.

**Proved in Lean with Arb normalization.** For T>0 and g≥0, 2TE≤1+T²(E+g)²≤exp[T²(E+g)²]. Cut.switchBound and Cut.integrated give

    R(T,g)/ρ ≤ 1/(64π^(3/2)) < .002807.

The ratio goes to zero as T→∞ since E≥1. For g=−3/2 the Gaussian is an approximate identity of area 2π, yielding 2π S_xy(3/2)/ρ≈.00989925. A prepared excited probe supplies that energy. In positive-gap excitation the switching work supplies E+g. A noise drive with squared Fourier amplitude per unit exposure 64π²/E across this band would produce the nominal differential weighting at leading order. This requires an imposed power spectrum and normalization. In particular the integrated positive-frequency power required is 32π log 2 in the convention dE/(2π), already larger than unit normalized exposure. Adjusting the coupling or power can match a rate but leaves it external.

**Certified by Arb/Acb.** [band.py](band.py) uses v=β, E=1/√(1−v²), dρ=v⁶E⁶dv/15. The common ρ is .078017196737158. Values rounded for R/ρ are

| T | g=0 | g=+1 | g=−1.5 |
|---:|---:|---:|---:|
| .5 | .002241 | .0007266 | .004828 |
| 1 | .0004799 | 6.950×10⁻⁶ | .008899 |
| 2 | 1.285×10⁻⁶ | 1.055×10⁻¹² | .01328 |
| 4 | 1.812×10⁻¹³ | 2.635×10⁻³⁵ | .01260 |

## The Fano test with missed particles

**Analytical count model, Z3 and exact integers.** As a separate apparatus model assume Poisson triggers of mean μ and independent observed multiplicity K at each trigger. This is a dilute-source hypothesis, not derived from the free cut. Total marks have mean μ E[K], variance μ E[K²] and covariance μ E[K] with the trigger count by conditioning. Perfect pairs give Fano 2 versus 1 for independent Poisson marks matched in mean. With independent half efficiency the pair law over K=0,1,2,3 is (3,6,3,0)/12. A correlated readout with extra pulses gives (2,9,0,1)/12. Both have first two moments 1 and 3/2. Their mean, variance and trigger covariance agree. The second law has E[K³]=3 instead of 5/2. [Z3](guards.py) checks both and the sharp maximum triple probability 1/12 with these moments and K≤3. Among 53 independent resolved triggers, zero triples has probability (11/12)⁵³<.01 under that rival and one under the ideal pair law. This requires an independent trigger tag even at K=0, no pileup or accidental triples, and known acceptance. It is a prospective coincidence discriminator, distinct from a test of record formation itself.

Duration comes from the background switching protocol and probe gap. Length comes from the supplied continuum, volume and momentum basis. A fundamental metric producing identical records remains allowed. Run bash replay.sh with the parent toolchain and LEAN_PATH.
