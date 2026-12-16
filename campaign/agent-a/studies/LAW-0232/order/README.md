# Can order records recover the same trace?

[Protocol](plan.md) · [Evaluator](order.py) · [Log](order.log)

**Conditionally yes.** A small interval's dimensionless scalar curvature can be inferred without an external clock in the uniform Poisson model. Density drift can counterfeit the complete order and even leave the optical Ricci measurement intact. The absence of a sampling law is an identifiability problem before it is a precision problem.

## Two chain readings, independent of a supplied duration

Work in 3+1 dimensions with signature −+++, positive scalar curvature for de Sitter, and an interval with fixed geodesically related endpoints near the central event. In the evaluator its proper duration is T and central unit tangent is u. These are generator inputs. The reader sees only membership and order of the internal marks. At fixed total N≥3 let fₖ be the fraction of unordered k-subsets that form a chain. Declare a missing interval or N<3 unresolved. Put j₂=10 f₂−1 and j₃=350 f₃−1.

For a constant scalar density per proper four-volume, use [Roy, Sinha and Surya, equations 31–32](https://arxiv.org/abs/1212.0631) for the small-interval expansion. Conditional on N, the positions are independent volume samples. The chain probability for one k-subset equals k! times its unconditional expected chain count divided by the kth power of the expected mark count. Its *relative* curvature coefficients are therefore αₖ−kα₁ and βₖ−kβ₁, with αₖ=−k/[3(4k+2)(4k+6)], βₖ=k/[3(4k+6)]. Write r=RT², a=Ric(u,u)T². The resulting relations through this order are

    E j₂ = 2r/315 − 2a/105
    E j₃ = 4r/315 − 2a/45
    r̂ = (2205 j₂ − 945 j₃)/2
    â = 315 j₂ − 315 j₃/2.

The factors 10 and 350 follow independently below. This is a normalized version of the small-diamond chain method. The exact linear coefficient inversion passes the 1% design gate, including trace-free and zero controls. One reading alone allows r=1,a=1/3 with j₂ mean zero in this linear system. This algebraic witness can be scaled arbitrarily small. No uniform finite-interval error at 1% follows. Higher derivatives, gradients, nonlinear terms, boundary selection and discreteness need separate bounds. Multi-size extrapolation must pay for smaller samples. An unconstrained trace reconstruction cannot separate site assignments by itself.

### Independent orientation and optical test

Use an orthonormal tetrad and three antipodal pairs of timelike unit tangents uᵢ±=√2 e₀±eᵢ. For equal T, half the sum of their a readings minus seven times the rest a gives r. For null directions kᵢ±=e₀±eᵢ the corresponding half sum of Ric(k,k)T² minus **four** times rest a also gives r. The symbolic test uses a general symmetric tensor, including off-diagonal terms. The latter requires directional optical focusing, affine normalization by local energy, subtraction of shear and expansion contributions, and a match to the same local event, observer and smearing limit. A single null ray or an unrelated path integral is insufficient. Null bundles do not by themselves fix rest Ricci.

The one-diamond chain estimator requires no marked velocity or direction. The overidentification tests require a prepared tetrad, endpoint labels and relative durations. Under the same uniform law one can correct a volume count using N/(1+â/30−r̂/180) and take fourth roots of ratios before comparing intervals. That operation is correlated with the chain estimate and does not independently certify density. It supplies no absolute scale. A fundamental metric with identical record statistics remains viable.

## A full-order rival

Take Ω=1/(1+κ x²), x²=−t²+|x⃗|², in a small patch around the origin with positive denominator. Compare

* uniform density ρ per proper volume of the metric g′=Ω²η,
* flat η with local Poisson intensity ρ Ω⁴ per coordinate four-volume.

Positive conformal rescaling preserves causal order, and the intensity measures coincide exactly. Couple both descriptions to the very same Poisson realization. **Every unmarked order, including overlaps of differently oriented diamonds with the same coordinate labels, is identical.** Coordinate labels are here only for the equivalence construction. Independent moving physical markers with specified equations of motion need not have the same endpoints in both descriptions. An independent clock or tidal measurement brings extra information.

At the origin the conformal connection vanishes and ∂ₐ∂ᵦ log Ω=−2κ ηₐᵦ. Substituting in the conformal Ricci formula there, Ric′=−2∂∂ log Ω−η □ log Ω=12κ η. Thus R′=48κ, Ric′₀₀=−12κ and Ric′(k,k)=0 for every null k. All null Ricci measurements at this point agree with flat space. A separate geodesic-deviation trace along the timelike center distinguishes these metrics if it is independently calibrated. Using â itself as that reading would accept the rival. The [calculation](order.py) also integrates the effect of the varying density to first order directly in the flat coordinates, obtaining shifts (8/15,8/7)κT² in (j₂,j₃), exactly the apparent curvature shift. The two durations differ only at higher order in the dimensionless curvature comparison.

## Exposure with the correlations included

Use the unit flat interval, radial distance b, and null variables U=t+1/2+b, V=t+1/2−b. Their normalized density is 12(U−V)² on 0≤V≤U≤1. For a fixed mark the preceding and succeeding subinterval fractions are A=(UV)², B=[(1−U)(1−V)]². The probabilities of a chain given that one mark are q₂=A+B and q₃=p₂(A²+B²)+2AB. Direct integration gives p₂=E q₂=1/10, p₃=E q₃=1/350. The [first projection of U-statistics](https://www.stat.berkeley.edu/~bartlett/courses/2013spring-stat210b/notes/7notes.pdf) gives leading covariance by integrating the outer product of hₖ=k(qₖ/pₖ−1). The shared marks are essential.

    N Cov(j₂,j₃ as a vector) → [[4,9],[9,527/22]]
    N Var(r̂) → 73327275/88.

Thus the asymptotic standard deviation near flatness is 912.833/√N. For an expected positive signal δ and a one-sided normal 3σ threshold at 90% power, use N≈(4.28155×912.833/δ)².

| δ | Approximate marks in the interval |
|---:|---:|
| .01 | 1.53×10¹¹ |
| 10⁻⁶ | 1.53×10¹⁹ |
| 10⁻⁹ | 1.53×10²⁵ |

These are local normal forecasts ignoring finite-size bias and instrument errors, not guaranteed exposures. At N=10¹² the standard deviation is about .000913. With density fixed, N scales as T⁴ and signal as T², so halving T loses a factor sixteen in signal to noise. Recording a total count alone is inadequate. The service must also provide comparabilities, or at least the totals of predecessors and successors for each mark, which give the 2-chain sum and the sum of products for 3-chains. Access to all such records at a later receiver is an expensive assumption. No cooling, storage, delivery or marker energy model has achieved these counts.

## Separate clock and ruler controls

The flat volume clock gives 2 for a 16-fold count ratio at mean level. Doubling the second density makes it read 2.3784. A common rescaling of all durations and lengths by λ and density by λ⁻⁴ leaves every count law intact.

For a spatial check use the [parent overlap ruler](../../LAW-0231/order/README.md) in a flat patch, with a common past tip and two equal-duration unit arms ending on a supplied rest slice. At separation d the endpoint time is S=√(1+d²/4). For one half-axis x≥0 the common transverse squared radius at t is the positive part of min(t²−x²,(S−t)²−(x+d/2)²). Numerically integrate over the half-axis and t, reflect and normalize by π/24. This independently agrees with the prior overlap inversion better than 10⁻⁸ for d=.5,1,1.5. These are length-to-arm ratios from overlap counts. In a curved patch the flat inversion requires additional curvature corrections. Giving the common region at d=1 a density multiplier 1.99676 and each unshared portion .61927 preserves the two arm means and mimics the overlap at d=.5. This latter witness matches these three count cells only. Additional subintervals test it. Neither ruler nor clock derives the absolute unit or excludes a matched fundamental metric.

Z3 checks two exclusions and three witnesses for the displayed linear inversion, scalar drift and clock ambiguities. The density equivalence, curvature expansion, first-projection variance argument and actuator assumptions lie outside the solver.
