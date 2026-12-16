# What can the gravitational response identify?

[Plan](plan.md) · [Endpoint extension](response-plan.md) · [Probe forecast](fringe-plan.md) · [Spectral proof](spectrum/README.md) · [Convolution](Transfer.lean) · [Angular integrals](Fringe.lean) · [Checks](checks.log)

## The hop dictionary

**Hypotheses on all gravity claims.** Use the [parent inverse](../LAW-0217/mass.md) for a scalar and a transverse traceless perturbation on supplied flat 3+1 spacetime. Take B=8 ln(2)/3, M_P²=B/(2π), positive μ=dS/B on squared masses t in [0,1] in the given tower units and Mⱼ=∫tʲ dμ. The identification of the stress measure, the spins and this inverse is imposed. No event rate is identified with stress, and no Poisson scale multiplier is applied. With positive Laplace frequency k in the time direction and Q=k², take

    H(Q) = M₁ − J(Q),    J(Q) = ∫ t²/(Q+t) dμ.
    J(Q) = Σₙ≥₁ (−1)ⁿ⁻¹ Mₙ₊₁ Q⁻ⁿ,    Q>1.

**P/C.** [Hops](spectrum/Hops.lean) proves the integral series including signed remainder at truncation N bounded in magnitude by M_{N+2}/Q^{N+1}. [Arb](spectrum/moments.log) gives the five successive magnitudes .06504655897, .045556987482, .0361154272764, .0300612219676, .0257629621544. A positive measure therefore gives alternating signs. Requiring a positive transfer on each path would already fail at the second term. Three positive poles plus the unchanged photon contribution [match M₀ through M₅](spectrum/README.md) while changing M₆, with relative scalar deficit below 1.58 parts per billion throughout Q≥2. This comparison carries no tensor or particle assignment.

**P/A.** For the forward massless sheet L=δ₊(x²)/(2π) the spatial radius integral leaves u du with uniform angles at time u. [Transfer.radial and single](Transfer.lean) integrate u exp(−ku) on [0,R] and prove the limit 1/k². Monotone integration identifies this limit with the full integral. The convolution is the pushforward under addition of the product measure. Transfer.convolution proves multiplicativity for an additive measurable time by integration on that product. Transfer.hops iterates to Q⁻ⁿ. Here all positive convolutions are locally finite by bounded depths on compact endpoints, and the Laplace integrals are finite by Tonelli. The time projection, sheet reduction and this application to spacetime are analytical. This is a representation of the inverse tail. Existence of the series alone cannot tell how many sites a signal visited.

## Two ways of producing the same inverse

**A/P.** In the interior of the forward cone put σ=T² in the endpoint rest frame. Two sheets give L*L=1/(8π) by integrating u δ(T²−2Tu)/(2π) at T/2. Convolving with one further sheet integrates u du up to T/2 with remaining chord T²−2Tu. With v=1−2u/T the factor multiplying a power σʲ is σ/4 times ∫₀¹(1−v)vʲdv=1/[(j+1)(j+2)] times σ/4, by [Fringe.split](Fringe.lean). Hence

    L^{*(j+2)}(σ) = σʲ / [8π 4ʲ j! (j+1)!],
    G(σ) = Σ_{j≥0} (−σ/4)ʲ M_{j+3}/[j! (j+1)!].

The series converges absolutely uniformly on compact σ ranges by factorial decay. The Laplace transform of the series is absolutely summable for k>1 by the positive convolution integrals. The operational hypotheses to compare are

1. **Resolved continuum.** Propagate every mass insertion separately with the coefficients in J. All intermediate coordinates can be addressed.
2. **Compressed order.** Use the [scale mixture](mixture.md), transmit M₂ on the calibrated single step and multiply the calibrated two-step weight by −G(A), A the chord square. Stop. Since the two-step mean is L⊗L, the interior mean is −G(σ)/(8π), exactly as in the first construction. The weight multiplier is bounded on every compact window. The finite absolute second moment survives there. This fits the desired Green function using its spectrum and the chord as inputs. It supplies neither a microscopic action nor a positive quantum state.

An off-site continuum propagator can also match the endpoint while failing the actual-site requirement. Conversely, even the [three-step repair](variance/README.md) for the order needs memory, and the [four-step ratio](../LAW-0217/turn/README.md) remains rational almost surely against a continuum non-atomic law. A probe requiring two distinct internal sites annihilates the compressed contribution. For example the isolated three-step term with both gates open at T=1 has coefficient +M₄/(64π)≈.0001796234. Distinct internal sites occur with full conditional measure in that term.

**Why the two previous obstructions are related.** With true resolved propagation the coefficient −M₃ requires the joint two-step mean. In the fixed hard chart the timelike gap r/√2 removes all sufficiently small positive chords. Under the [parent variation assumption](../LAW-0217/mass.md) even the endpoint has Q(M₂−QJ_order)→0 against M₃>0. An independent height profile can fill some or all bins but the [parent bound](../LAW-0217/rare.md) P≤D s² Tail(s) forces E[V²]≥1/(16D Tail(s))→∞ for unit joint transfer, times M₃² for the signed coefficient. Both tests ask for mass near the null sheet. The soft bound alone says nothing decisive about an endpoint-only fit. In the mixture each conditional chart still has its own gap. The high-frequency limit cannot be interchanged with the scale average.

## A finite probe that separates the mechanisms

**A/P/C.** Fix X=(1,0,0,0). Compare interior response densities at that endpoint, with a multiplicative cos(2πz) at **only the first internal vertex** in the source frame. Normalize by the magnitude of the ungated interior J, G(1)/(8π)≈.00163915. This is an ensemble density evaluated by disintegration. The probability of a site at any prescribed X is zero. A finite endpoint aperture needs its own error budget.

On two hops the split is uniform on a sphere of radius 1/2. Its constant mode is one and the cosine averages to zero. On three hops the remaining pair has constant density so the first depth has probability density 8u on [0,1/2]. Its angular average integrated against that density is ∫ 8u sinc(2πu)du=4/π² with sinc(x)=sin(x)/x. [Lean](Fringe.lean) proves the reduced integrals and the separation inequality. The first surviving term is positive. Every further term has magnitude bounded by the corresponding ungated magnitude. The fourth term starts at M₅/(1536π), and subsequent ratios are ≤1/48 by t≤1. Thus

    signal = M₄/(64π) · 4/π² ≈ .00007279862,
    tail ≤ M₅/(1536π) · 48/47 ≈ .00000636223.

For a uniform additive error ≤.01 in the gate value anywhere in the diamond, subtract or add .01 times M₃/(8π)+M₄/(64π)+the tail bound, with the factor .01 applied to the entire sum. This also covers the compressed case. [Arb and Z3](checks.py) give normalized absolute response **≤.013 compressed, ≥.028 resolved**. The sign of the resolved amplitude is positive in J convention. A controlled coherent reference, path history, external phase profile, spatial unit and first-site selectivity are assumptions. A gate that hits all vertices or an unknown response to the probe can defeat this test.

## Charge and color controls

**A/C.** A gauge transformation of the whole path telescopes to endpoint phases. The filter above instead needs a physical intervention, for example the real part of a relative phase between coherently recombined routes. For conditional real transmission amplitudes u,v in [0,1], probabilities (u²+v²±2uv cos φ)/4 and loss 1−(u²+v²)/2 sum to one by Z3. For the [earlier attenuation law](../LAW-0216/interference.md), m=2/5 and s=ln(16)/15 give dark probability s(s−m²)/2≈.00229563. Shared attenuation gives zero, or the same fringe with phase-flip probability .06719149. Held-setting products separate these two models at .03416555 versus .0625. This is an auxiliary passive analogue. The signed transfer weights and the amplifying memory register lack a passive implementation.

On the two-step split use prescribed relative color transport diag(exp(i2πz),exp(−i2πz),1). The mean normalized trace is 1/3 against 1 with no relative phase. The fourth moment is the constant coefficient of (x+1+x⁻¹)⁴ divided by 81, exactly 19/81. This differs from the earlier independent Haar, clock-shift and center controls. No color dynamics or nuclear force follows from the probe.
