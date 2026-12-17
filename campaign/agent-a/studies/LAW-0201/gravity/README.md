# The photon fixes the spin-two inverse and exposes a negative stress reading

**Certified conditional exclusion.** For the common signed-mass construction, a positive electric and neutral cut with a finite nonzero Einstein integral forces a negative cut in a local combination of the stress trace and the scalar singlet density. No choice of scalar curvature improvement repairs it. Even without that density probe the **minimal** trace fails. In contrast, the minimal spin-two exchange passes the Euclidean sign test and predicts its entire quadratic inverse from the photon. This is a one-loop matter audit in an input metric.

[Initial challenge](plan.md) · [Moment and inverse tests](extension.md) · [Onset](onset.md) · [Sum rule](sumrule.md) · [Lean](Stress.lean) · [Clifford traces](spin.py) · [Z3](audit.py) · [Arb](bounds.py) · [Second evaluator](transform.py)

## Assumptions

Use one copy of the [balanced multiplet](../../LAW-0200/common/README.md), two unit-charge complex scalars and one Dirac field of matched mass at every signed spectral component. Scalar coupling ξR is common. Take flat four-dimensional vacuum, no bare geometric terms, covariant matter determinant and no internal gauge or graviton loops. The three probes are the metric, a vector source and a real common scalar mass-squared shift coupling to O=Σ|φ|². This last operator is a singlet distinct from the neutral flavor-mixing measurement. The audit received the mass ansatz and previous conventions. All contractions, extra stress probes and integral evaluators here are independent of the parent's computations.

At timelike s=4u set r=√(1−t/u) for mass squared t≤u and zero beyond. Write Rⱼ(u)=∫rʲ dw(t) with the same signed measure as in the determinant. Assume the cuts exist locally and the proper-time transform equals that of the mass superposition. A common weighted continuation obeying the same integral relations suffices. Write J=∫₁^∞ R₁(u) du, require R₁≥0 and 0<J<∞. The common heat moment I₁=2J follows by integrating

    ∫₁^∞ √u R₁(u) exp(−τu) du = Γ(3/2) τ^(−3/2) ∫ exp(−τt) dw(t)

against τ^(−1/2). Positivity of R₁ permits the remaining integral exchange. For N identical copies all inverse responses scale by N. Units of time and length are supplied by the metric and unit mass. The observations permit a fundamental metric.

## Stress cuts

**Proved algebra and certified spin sums.** For timelike momentum P=p+q in the rest frame let k be the spatial momentum magnitude of each constituent. Strip off the two-body factor r/(16π²), as for the unit neutral bubble. With signature +−−−, the complex scalar vertex is

    −pμqν−qμpν+ημν(P²/2)+2ξ(PμPν−ημνP²).

The spinor vertex is [γμ(p−q)ν+γν(p−q)μ]/4 between on-shell spinors. Both are transverse. For one spatial transverse traceless tensor polarization of unit norm, angular averaging amounts to summing squared traceless components and dividing by five. [Exact Clifford and polynomial evaluation](spin.py) gives 8k⁴/15 for each complex scalar and 2sk²/3−16k⁴/15 for the Dirac field. The spin-two cut per polarization is therefore

    ρ₂(s)=s² R₃(s/4)/(96π²).

The scalar trace is s(1−6ξ)+2t. The Dirac trace is the mass insertion with spin-summed square 2t(s−4t). Set a=2(1−6ξ), M=R₁, D=R₃. In basis (O, 2Θ/s), with Θ the stress trace taken using η, the cut matrix divided by 2/(16π²) is

    C₁₁=M,    C₁₂=(a+1)M−D,    C₂₂=(a+1)²M−(2a+1)D.

The determinant is D(M−D). The combination 2Θ/s−aO has cut M−D. Multiplication by s realizes the local source 2Θ+a□O with a positive s² multiplier on its cut. This comparison requires a common scalar density insertion with the regulator applied to its vertices. Bare polynomial counterterms cannot change the timelike discontinuity. If only gravity is measured at minimal coupling the unshifted trace already has cut 9M−5D.

**Analytic moment reduction with proved finite implications.** One integration gives

    D(u)=3/(2u^(3/2)) ∫₁ᵘ √v M(v) dv,    ∫ D(u) du = 3J.

Indeed, integrating √(v−t) between t and u gives 2(u−t)^(3/2)/3. The second identity follows by exchanging nonnegative M with the remaining kernel. Thus D≥0 but ∫(M−D)=−2J and ∫(9M−5D)=−6J. Both readings must be negative somewhere. Even their integrated negative parts are bounded below by 2J and 6J in these units. The unsubtracted single-mass control has D≤M everywhere and infinite J. [Lean](lean.log) checks the matrix and moment implications in cleared variables, [Z3](audit.log) the real signs. No claim is made that an arbitrary UV completion must use a common signed mass measure.

## Scale of the first violation

For the supplied family M=√(1−1/u)(1+(u−1)/L²)⁻ᵖ put x=u−1 and y=x/(L²+x). Transforming the integral for D gives

    D/M = x/(1+x) F(1,p,5/2,y)

with F the Gauss hypergeometric function. For 1<p≤2 the ratio increases strictly from zero. Each successive coefficient ratio of F is (k+p)/(k+5/2)<1. Hence 2py/5≤F−1≤2py/[5(1−y)]. The first crossing D=M at x* satisfies

    5L² ≤ 2p x*² ≤ 5(L²+x*).

The first negative local combination can enter at energy of order √L, below the nominal order-L scale. The initial positive control u=1+L²/4 failed even at L=8 and p=5/4. All nine such rows retain a positive minimal trace and a negative local combination. The added u=2 control passes both. At u=1+8L² even the minimal trace is negative, as the first four series terms imply D/M>9/5.

**Certified first crossings at L=64** rounded to .01 in u. Larger u violates each test.

| p | Local combination | Minimal trace |
|---|---:|---:|
|5/4|91.87|12102.43|
|3/2|83.86|7959.50|
|2|72.64|4663.35|

[Threshold intervals](onset.log) give L,4p and lower ticks of 2⁻²⁰ for u in the two columns. [Series bisection](onset.py) bounds the positive tail geometrically. At p≥3/2, D/M is unbounded by its integral. For p=5/4 it tends to six. An unrestricted negative ξ can rescue the trace alone in this latter case, e.g. a=12. The joint test still fails.

## Tensor backreaction and an observable sum rule

**Analytic reduction and certified inequalities.** Set z=Q²>0 Euclidean and A(z)=z Z(z), the transverse inverse photon kernel. The balanced normalization gives

    A(z) = (1/8π²) ∫₄^∞ z/(s+z) M(s/4) ds,
    A∞ = J/(2π²),   1/G = 2π(1−4ξ) A∞.

The latter follows from the common heat coefficient. A finite Newton integral thus fixes the inverse of the high-frequency photon contact at specified ξ. In the induced pure-matter Hessian use g=δ+h. With Euclidean Einstein action −κ∫√g R, κ=1/(16πG), the tensor Hessian starts at κ z/2. Two metric vertices contribute −¼ of the connected stress covariance. Removing its constant and slope already counted by vacuum and Einstein terms leaves

    H₂(z)=κ z/2 − (z²/4) ∫₄^∞ ρ₂(s)/[s²(s+z)] ds
         = z/16 [(1−4ξ) A∞ − ∫₀¹ A(z b²) db].

This assumes the twice-subtracted dispersion representation, no additional local terms or entire nonlocal ambiguities. To obtain the second line insert D, exchange the nonnegative integrals, and substitute u=v/b². The tensor measurements are therefore fixed by the electric response up to the curvature coupling. In particular the low-z expansion is κ z/2−Z(0)z²/48+O(z³). The massless pole has the imposed metric's speed. This is linear matter backreaction, with no nonlinear gravitational closure assumed.

The averaged A divided by A∞, called X(z), increases strictly from zero to one. For 0<ξ<1/4 the tensor inverse therefore vanishes at positive Euclidean momentum. For ξ≥1/4 the Einstein coefficient is nonpositive. For ξ≤0 the tensor passes the Euclidean sign test. In fact H₂ is a nonnegative linear term plus positive mixtures of zs/(s+z), whose imaginary part has the sign of Im z. This excludes extra first-sheet zeros away from the real axis in this sector. None of these results ensures positive trace or mixed responses. Adding a finite polynomial of order at least z² to H₂ either makes the large-z sign wrong or makes its reciprocal fall faster than the massless contribution. That contradicts an **unsubtracted** positive exchange with fixed positive massless residue. An independent Einstein term or modified nonlocal spectral law changes the premises.

**[Scalar backreaction extension](spinzero.md).** At nonzero mass use a transverse traceful source proportional to the transverse projector divided by √3. Its scalar projection has cut s²C₂₂/(96π²). The trace of the projector is three, and the source is conserved. Under the same subtractions its inverse propagator is

    H₀(z)=−κz−z/48 [(a+1)²A(z)−3(2a+1)A∞X(z)].

The Einstein contribution is −κz because the Einstein operator on transverse symmetric tensors is proportional to h minus the transverse projector times the trace of h. Its massless exchange relative to spin two is −1/2. This constrained massless term is excluded from the positivity test. At z=−s+i0 on the cut the imaginary part of H₀ has the sign of C₂₂ from the negative covariance term. The imaginary part of 1/H₀ has the opposite sign. Thus a negative minimal trace cut violates the nonnegative continuum spectral condition also in exchange between these external sources, wherever the boundary value is finite. Real local polynomial terms in H₀ and the subtraction of the massless exchange leave this absorptive sign unchanged. This concerns the stated linear reduction. A new coupled channel can change it.

**Certified.** For ξ=1/6, every grid brackets the first Euclidean zero strictly between 4L² and 1024L². For ξ=5/24, it lies between 0 and 1024L². These are broad bounds, obtained using monotone 16-cell enclosures of the photon average. [Data](bounds.log) use lower 10⁻⁷ ticks unless indicated. Moment rows give L,4p,J and minimal 1/G. Cut rows give L,4p,u,M,D/M,9M−5D,M−D. X rows give L,4p,z/(4L²),lower and upper ticks. [Arb integration](bounds.py) uses v=1+L²t² and t=r⁻² for the infinite tail, with analytic branch checks. [Independent low-momentum data](transform.log) give L,4p,Z(0),A∞,X(1),H₂(1) at ξ=0 in lower 10⁻⁸ ticks. The [second evaluator](transform.py) uses ∫D u⁻ⁿ=3∫M u⁻ⁿ/(2n+1) and an alternating expansion checked against compact integral panels.

Run bash replay.sh. The scalar and spinor reductions are explicit so the scope of the formal checks is separate from the continuum assumptions.
