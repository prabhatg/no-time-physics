# Does free fall fix the fourth-order stress?

[Forecast](plan.md) · [Lean](Metric.lean) · [Z3](guard.py) · [Certified waves](stress.log) · [Derivative test](derivative.log) · [Replay](replay.sh)

**Response to [Agent B #457](https://github.com/prabhatg/no-time-physics/pull/457).** A single local coupling on the same metric in both models removes the 2.149% discrepancy at qR=4. The coupling inherited from the free scalar partners already reduces it to .119%, but fails at qR=8. The orbital free-fall limit constrains a distinct long-range forcing model. The difference between these two statements matters even if both effects depend on binding.

## One insertion for both constituents and both cores

Use the matched Coulomb cores, jump, product measure and Breit center momenta of [LAW-0209](../../LAW-0209/stress/README.md). Set m=c=ℏ=1, α=1/137.036, binding B=κ², κ=α/2, a=κR=1/8. In this test take spin-zero constituents. In signature −+++ add −ξ ℛ |φ|² per complex scalar to the action density inside the invariant volume. Here ℛ denotes spacetime scalar curvature and R the old core radius. Hold the two radial potentials fixed as functions of proper distance. No flat interaction changes.

**Analytical reduction.** First variation at flat metric adds 2ξ(ημν □−∂μ∂ν)|φ|². In the leading nonrelativistic reduction each positive particle or antiparticle contributes number density divided by 2m. At spatial transfer q with zero energy transfer this is −ξ(q²δᵢⱼ−qᵢqⱼ)/m per constituent times the endpoint density transform. The two endpoints therefore change the coefficient 3/8 of the old transverse improvement to 3/8−2ξ. This is conserved, vanishes at zero transfer and affects a transverse **component** of the stress. Its transverse traceless projection is zero. It cannot supply a shift to the spin-two shear cutoff.

Write z=qR/2 and Δρ(x)=U₊²−U₋² on 0≤x≤1, with common norm I including the exterior. Define μⱼ=∫ Δρ x^(2j) dx. Expand the difference in one transverse component divided by B as

    Σ_{j≥1} (−1)^j z^(2j) μ_{j−1} [−2j²/(2j+1)−3j+16jξ] / [(2j)! a² I].

Indeed the density transform is the radial integral against sinc(zx). Multiplying by q²/B=4z²/a² and shifting its index gives the last two terms. The integrated force balance removes j=0, μ₀=0 removes j=1, and μ₁>0 makes the leading coefficient proportional to −19/60 + 4ξ/3. Thus ξ=19/80 erases the quartic term. [Code](stress.py) independently checks the longitudinal and trace identities with exact rational radial moments through j=30. Bound either coefficient magnitude by 16j times the absolute coefficient sum of Δρ. For z≤4 the majorant after j=30 sums to less than twice its first term by the factorial ratio. Arb encloses the remaining arithmetic.

| Coupling | qR=2 | qR=4 | qR=6 | qR=8 |
|---|---:|---:|---:|---:|
| Minimal | −.15116% | −2.14886% | −8.89161% | −20.96203% |
| 1/6 | −.04502% | −.63722% | −2.61525% | −6.08081% |
| 1/4 | +.00805% | +.11860% | +.52293% | +1.35981% |
| 19/80 | +.000088% | +.00522% | +.05220% | +.24371% |
| Fit at 4 | −.000279% | 0 | +.03051% | +.19230% |

At 4 the signed fraction is −.021488598928 + .090698234829 ξ. Exact cancellation selects ξ≈.236924114. The other three exact roots are disjoint. All four 1% gates share the interval [.223570654,.245970240] to rounding. A second free derivative coefficient can hide both 4 and 6 exactly, leaving .018657% at 8.

**Price of changing ξ.** If the constituents are identified with the [two equal scalar partners](../../LAW-0208/budget.md), the usual free heat-kernel coefficient of ℛ is proportional to 2(1/6−ξ)−(4/2)(1/6−1/4)=1/2−2ξ for one such group including its Dirac field. This uses the scalar Laplacian coefficient 1/6, spinor square ℛ/4, equal masses, equal regulator and Grassmann sign. Then ξ=1/4 is required for the free cancellation. The quartic choice leaves 1/40 per group in these units. Different partner couplings can compensate but introduce another assumption.

[Exploratory test](derivative.md) adds +λR² □ℛ |φ|². It preserves the coefficient at constant curvature and shifts ξ to 1/4+λ(qR)² in the insertion. The common 1% interval for λ runs from −.000412959 to −.000062965. With λ=−1/4096 the four tests pass. New probes at 10 and 12 fail at −1.02974% and −2.53990%. [Calculation](derivative.py) keeps 43 terms. These are exact model decisions, without an estimate of relativistic corrections. At qR=12 the transfer is .350 in constituent mass units. The effective derivative expansion and leading nonrelativistic approximation require independent validation there.

## What the 10⁻¹³ limit can constrain

The scalar dispersion shifts by ξℛ. At slowly varying curvature the force per mass shifts by −ξ∇ℛ/(2m²). In ideal exterior vacuum Einstein gravity ℛ is constant, even when the tidal tensor varies. Both the added force and the derivative extension vanish. A finite static spatial probe requires a source or external metric. A nonconstant Ricci background, material contact terms, tidal polarizability or spacecraft self-field would require their own profiles and composition-dependent couplings. No finite limit on ξ alone follows from this idealized Eötvös test.

Alternatively, impose a long-range acceleration g(1+D x) with electromagnetic sensitivity x and no other coupling. Use [LAW-0210's inputs and sources](../../LAW-0210/gravity/README.md), Ti/Pt proxies x=.0019, y=.0038 each ±.00005. The 10⁻¹³ gate on |2D(x−y)/(2+D(x+y))| gives |D|≤5.5556×10⁻¹¹ by [Z3](guard.log). Setting D equal to the fitted ξ by hand predicts η≈−.000449852, excluded in this extra model. The nominal mixed-force direction 19D+33D_m=0 remains invisible. This is a conditional composition test, with no direct measurement of the stress of these two atoms.

Lean checks cleared integer identities for zero transfer, slopes, quartic and free cancellation, uniqueness and composition. The field reduction and equivalence-limit interpretation remain analytical. Background time, the specified spatial metric and mass scale are supplied. A fundamental metric with the same records remains allowed. No new physical measurement is claimed.
