# Does finite bandwidth cure charged recoil?

**Certified conditional exclusion.** On side 2π at W≥32 in the tested set, preserving 99% of the induced contact through Euclidean frequency 2 makes the mass subtraction too large at strength 1/8. At 1/4 this already happens at W=16. This extends the [physical audit](../pair/README.md) to a lower frequency by imposing the stronger condition that the contact itself is identifiable. Frequencies are in inverse Hamiltonian time, lengths from the pitch. The result permits a fundamental metric.

[Plan](plan.md) · [Moment proof](Tangent.lean) · [Z3](verify.py) · [Arb](bound.py) · [Floors](bound.log)

Use the bulk band and vertex prescription of the physical audit, L=W. Keep Gauss and the positive propagating spectrum. Replace just the matrix B⁻¹ by an arbitrary positive oscillator mixture with its exact static response. At each nonzero transfer and each spatial component let dμ be the oscillator weights divided by frequency squared and normalized by the static diagonal. Require the replacement's diagonal at ν to retain at least 99% of its static value. Thus E h(Ω) ≥ .99, h(x)=x²/(x²+ν²). This test concerns the Euclidean kernel, with no claim that a particular detector can resolve a separate contact.

**Proved algebra.** At m=√99 ν the tangent of h majorizes h everywhere on x≥0. The difference after clearing denominators is ν²(x−m)²(2mx+m²−ν²). Hence E Ω ≥ m. For y the recoiling matter energy, the tangent of c(x)=x²/(x+y) minorizes c, with numerator y²(x−m)². Therefore E c(Ω) ≥ m²/(m+y). These inequalities also follow by integrating the tangents directly, with infinite cost allowed. A single pole at m saturates this moment bound. Z3 checks real signs, Lean the polynomial identities. No optimizer is needed.

The weighted current bound in the audit retains a fraction ≥Ω/(Ω+y) of the seagull after both charge orders. Discard positive curvature, Gauss and remaining oscillator costs. In that leading approximation,

    2δ₀ ≥ (g λ/2) Σ_{q≠0,i} Sᵢ [B⁻¹]ᵢᵢ m²/(m+y_q).

The right hand side is a necessary cost, not an upper estimate of the full shift. If it exceeds one, fitting the unit rest mass forces negative bare mass squared in this prescription. The first-mode normalization is λ=Z_L(1)/(8V). We evaluate the diagonal via rank-one inversion and reduce to one direction by cubic symmetry. The independent wire slopes agree to their published precision after rounding down to 10⁻⁷. Columns give W, slope, lower bounds at ν=2,4 for g=1 in 10⁻⁷ units.

| W | ν=2 | ν=4 |
|---:|---:|---:|
|8|.2379|.5178|
|12|.4198|.9431|
|16|.6080|1.4053|
|24|.9776|2.3723|
|32|1.3228|3.3413|
|48|1.9288|5.1851|
|64|2.4362|6.8595|

Values rounded down. A floor below one is inconclusive. All statements assume the retained poles admit a positive completion and the specified vertex expansion applies. This check is independent of the separate localized boxes. It leaves open a new time regulator, changed vertices, redistribution between the contact and old poles, or a different interacting state.
