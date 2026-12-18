# A conserved energy and a phase clock disagree at finite step

**Independent physical audit.** In the sliced lattice trial, the simplest lapse variation fails a necessary energy conservation test. Replacing the lapse source by an exactly conserved energy restores that test but changes the measured redshift. There is a general obstruction to matching the phase frequency by a finite-range quadratic source on a continuous band.

[Inputs](design.md) · [Lean](Stress.lean) · [Axioms](Stress.log) · [Tests](test.py) · [Z3 and Arb](test.log)

## Couple to an external geometry

Use the [study action](../plan.md), one real scalar, c=ℏ=1, periodic boundaries. Define forward differences Dₜ with denominator b and Dᵢ with denominator a. Supply external lapse N and spatial scale factors Aᵢ at the start of each forward edge. Prepare a fixed set of mode labels in the preferred slicing. The minimal trial is

    S = Σ ba³ N (∏ Aᵢ) [(Dₜφ)²/N² − m²φ² − Σ(Dᵢφ)²/Aᵢ²]/2.

Let pᵢ=2sin(kᵢa/2)/a, s=m²+Σpᵢ², x=b²s. In the stable band 0<x<4 the positive principal quasifrequency E obeys 4sin²(Eb/2)=x. The flat inverse kernel derivative at E is 2ω, with ω=sin(Eb)/b=√[s(1−x/4)]>0. Use the conserved symplectic normalization of a positive mode on a spatial volume V, φ=exp(i k·r−iEnb)/√(2Vω). Indeed the temporal link product iV(φ*ₙφₙ₊₁−φ*ₙ₊₁φₙ)/b is one. A one-quantum minus vacuum quadratic expectation uses twice the real part of the corresponding mode bilinear. This is free-field normalization with a chosen vacuum, without an interacting gravity theory.

At flat geometry, the source −δS/δN per cell volume and step is

    e_min = [(Dₜφ)² + m²φ² + Σ(Dᵢφ)²]/2 .

The integrated one-quantum response is s/ω. The positive pressure from varying ln Aᵢ integrates to pᵢ²/ω because the on-shell mean Lagrangian vanishes. These are also ∂E/∂N and −∂E/∂ln Aᵢ from the dispersion relation for uniform N,Aᵢ, at fixed coordinate momenta. In contrast, group velocity gives kᵢ ∂E/∂kᵢ=kᵢsin(kᵢa)/(aω). Straining the cutoff at fixed mode number changes the edge length as well as physical momentum. The two pressure formulas need not coincide. For the axis holdout in units a=1 they give .883084 and .808238 respectively.

## A necessary local Ward test

Conservation in a periodic box requires that total energy remain constant on every free solution, even a coherent standing wave. For homogeneous displacements φₙ₋₁=φₙ=1, φₙ₊₁=1−x with x=b²m², the jump in 2b² e_min is x². No periodic spatial divergence cancels a nonzero sum. Thus this particular external lapse coupling fails the usual flat energy identity. Its time-averaged one-mode matrix element alone would miss the problem.

An alternative local source, with f=φₙ and h=φₙ₊₁, is

    e₊ = [(h−f)²/b² + m²hf + Σ(Dᵢh)(Dᵢf)]/2 .

For p=φₙ₋₁, z=h−p, define the backward spatial difference Dᵢ⁻ and flux Jᵢ(r)=−Dᵢf(r) z(r+a êᵢ)/(2b). The difference equation implies

    (e₊−e₋)/b + Σ Dᵢ⁻ Jᵢ = 0 .

Indeed twice the time and mass contribution to the energy difference is z Σ Dᵢ⁻Dᵢf. Adding the spatial contribution Σ(Dᵢz)(Dᵢf) gives the requisite product difference. The identity is exact. In each real Fourier oscillator the integrated energy is proportional to (h−f)²+xhf, positive definite for 0<x<4. Local densities need not be pointwise positive. At x=0 the constant shift is a zero mode. At x=4 the quadratic form degenerates. The failed control b=a at the massive zone corner has x=49/4.

The one-quantum value of this conserved energy is s(1+cos(Eb))/(2ω)=ω. Throughout the stable positive band,

    ω < E < s/ω .

The inequalities reduce to sin(Eb)<Eb<2tan(Eb/2). Thus three candidate energies separate. The test addresses the ordinary time component of stress conservation. Neither the required momentum stresses and gravitational equations nor a full generally covariant Ward identity follow from it.

## Matching the same calibration

Replace the linear lapse coupling around flat space by −Σ ba³(N−1)eκ with

    eκ = e₊[φ] + κ b² Σ e₊[Dᵢφ].

The gradients solve the same flat equation, so this gives another conserved source and flux. It adds a finite-neighbor gravitational interaction without changing the flat spectrum. Its uniform lapse response is Cκ=ω(1+κ b² Σpᵢ²). The derivative follows either from the forward matrix element or by shifting the quadratic pole. Minimal coupling gives Cmin=s/ω. Calibrate each response by rescaling the external lapse perturbation such that the massive rest mode has unit fractional shift. This one common calibration within each candidate costs the absolute gravitational coupling. Compare the fractional change of a traveling mode frequency relative to the rest clock per calibrated lapse increment,

    R(k) = [C(k)/E(k)] / [C(rest)/E(rest)] − 1 .

This vanishes for the reference mode itself. The predicted signs are for increasing positive lapse. In a prepared weak static comparison of supported equal-coordinate cavities, record beat ratios in two regions with a small differential lapse, holding mode numbers and spatial factors fixed. To first order the difference in log ratios equals R times the calibrated lapse difference. A common multiplicative clock factor cancels. This proposal requires a preparation and a calibrated reference, fixed supports, known strain and an adiabatic comparison. No gravitational generator, transport noise, material cavity or achievable sensitivity is claimed. The model-specific local clock ratios are measurable in principle only if the preferred spacing is physical.

| ma | Direction at ka=1 | Minimal | Conserved κ=0 | Conserved κ=1/6 |
|---|---|---:|---:|---:|
| .5 | axis | +.020376 | −.039187 | −.002381 |
| .5 | diagonal | +.021610 | −.041472 | −.002630 |
| 0 | axis | +.014656 | −.028469 | +.008749 |
| 0 | diagonal | +.015860 | −.030743 | +.008534 |

The massless rows use the same massive rest standard. The choice κ=1/6 matches the leading moving correction of E/ω after rest calibration. The two conserved rules differ despite identical rest response. A single new mode can separate them given precision on R below .001.

## Why no finite stencil exactly repairs all clocks

**Analytical extension after the benchmark.** On an axis set Z=exp(ika) and W=exp(iEb). Then W+1/W=2−b²[m²+(2−Z−1/Z)/a²]. W is algebraic in Z. The forward one-quantum element of any translation-invariant quadratic source involving a finite number of shifts of this free field with constant coefficients is a Laurent polynomial in Z,W divided by 2ω up to a constant. Conjugate factors give inverse powers on the real band. Since ω=(W−1/W)/(2ib), the element is algebraic in Z. Finite sums and constant calibrations preserve this property.

If it equaled the unwrapped E on an open stable band, equality would continue as analytic germs along paths avoiding branch points. Near Z=∞ one quadratic branch of W has a simple pole and the other a simple zero for b/a nonzero. Repeated circuits there shift log W by nonzero integer multiples of 2πi, with infinitely many values of E. An algebraic function permits only finitely many. This excludes exact equality on an open band. It does not exclude matching finitely many modes in a finite box, changing the time generator, or an infinite-range source. In fact multiplying each oscillator's conserved energy by E/ω works exactly and is spatially nonlocal. Equality of energy and phase frequency is an additional physical requirement on this proposed coupling, not mandatory for a discrete evolution with only quasienergy conservation.

Lean verifies the time and link product identities, oscillator positivity, minimal lapse failure, conserved matrix element reduction and strict separation of the two source energies. Z3 checks six reduced algebraic cases, including the absence of one constant renormalization matching the two sources at unequal x. Arb bounds the mode comparisons and pressure numbers. The field interpretation, analytic continuation and physical extrapolation are outside Lean. Run bash replay.sh in the study environment.
