# Finite variance at every fixed power can hide a wrong dynamics

[Initial proposal](plan.md) · [Variance repair](stronger-plan.md) · [Local labels](extra-plan.md) · [Lean](Transfer.lean) · [Independent noise audit](noise/README.md)

**Analytical countermodel with Lean steps.** There exists a single random marked order whose averaged retarded endpoint response equals the continuum target at every fixed positive integer power, with finite ordinary count variance and finite second moment of each fixed power's local absolute row mass. Its preparation includes the solution being tested. It is signed, nonergodic and fails an intermediate measurement. This distinguishes weak endpoint equality from a local physical law.

## Hidden state and target

Use one random orientation and translation of the [integer Lorentz lattice](../LAW-0215/variance/chamber.md), with a global random spacing r. Retain each site independently with probability h. If the desired spacing law at a typical event is p, use the ordinary density p r⁴/(hZ), Z=∫p r⁴/h. Both choices below have finite Z. Times and lengths are supplied to the preparation. The reader gets the retained order and the prepared edge labels. Thinning can erase witnesses for primitive steps.

| Version | Palm density p up to normalization | Retention h | Count variance | One-step variance | Two-step variance |
|---|---|---|---|---|---|
| Frozen | r²/(1+r)¹⁰ | r²/(1+r²) | finite | finite | **infinite** |
| Revised | r^(5/2)/(1+r)¹⁰ | r/(1+r) | finite | finite | finite |

Let K=−∫t² G_t dμ for the same normalized positive compact law on 0≤t≤1, including unit mass as a test. Put σ=τ²−|x|², s=√σ, d=M₂/(2π). Then K=−d δ₊(σ)+θ₊(σ) f₁(s) with f₁(s)=∫t^(5/2)J₁(√t s)/(4πs)dμ. Write K^{*m}=θ₊(σ) f_m(s) for m≥2. For clarity, these functions can be computed without convolutions. Draw m independent t_i with law t²dμ/M₂ and uniform simplex weights u_i, and let T=Σu_i t_i. Then

    f_m(s) = (−M₂)^m s^(2m−4) E[Φ_m(T s²/4)]
             / [2π 4^(m−1) (m−1)! (m−2)!],
    Φ_m(x) = Σ_{j≥0} (−x)^j (m−2)! / [j!(m−2+j)!].

This follows by writing each 1/(Q+t_i) as an exponential integral, conditioning on the sum of the exponential parameters, and inverting (Q+T)^−m by (m−1) mass derivatives of G_T. Equivalently expand in T/Q for Q>1 and use the massless cone powers in [the local model](positive.md), inductively integrating the next null shell in the endpoint rest frame. Φ_m is the characteristic function of one coordinate on the uniform unit sphere in dimension 2m−2 at argument 2√x, by its even moments. Thus |Φ_m|≤1. In particular f₂(0)=M₂²/(8π) and f₃(s) starts at −M₂³s²/(64π).

## A single marked matrix

First draw m globally with probability 2⁻ᵐ and give each vertex an independent uniform color in 0,…,m. Only arrows i→i+1 are allowed. For the revised local-label variant instead give vertices independent labels (m,i) with probability 1/[m(m+1)²] per label. Their total law sums to one by telescoping. Allow only arrows preserving m and increasing i by one. Define c_m as the unconditional probability of the required labels on an ordered segment of m+1 sites. It is 2⁻ᵐ/(m+1)^(m+1) in the first case and [m(m+1)²]^−(m+1) in the second. The labels randomize the allowed number of hops. The hidden spacing is still common to the realization.

Use C₀=1/(8πV), C₁=1/(24V) from the [parent orbit calculation](../LAW-0215/variance/chamber.md). For m=1 use retained primitive null and unit timelike arrows, with the color filter above. Give each null arrow weight −d r²/(C₀ c₁ h). This yields −d δ₊ after the site and mark averages. In contrast to [LAW-0215](../LAW-0215/shells.md), the factor c₁ and the two colors forbid **every** consecutive pair on this branch. They delete both the old spurious 9/(385π²C₀) exponential repeat and the wanted timelike paths.

For all m, including m=1, find segments of m equal consecutive unit timelike lattice steps v. Require every site retained and labels 0,…,m. Give the m edges equal magnitude with signed product

    A_m(r) = 2 m⁴ r³ f_m(mr) / [C₁ p(r) c_m h(r)^m].

If the product vanishes use zero. For m>1 choose independent fair signs on the first m−1 edges and set the last to realize the prescribed product. Use independent sign sets across segments. An edge can belong to at most one complete segment since its position follows from its labels and its displacement fixes the other sites. Segments can meet at vertices. A full set of labels is prepared in advance, including consistency with sites later than the first transmission. There is no claim of generating these labels by a causal update from the unmarked past. The source is chosen after preparation.

**Why every power works.** For a path in a matrix power the colors restrict its length to ≤m. Every nonempty proper subset of a segment has zero expected sign product. [Transfer.vanish, square and complement](Transfer.lean) prove this by flipping one independent bit, including subsets using the forced final edge. Conditional on sites and labels, a mixed path therefore averages to zero. At power m only a complete straight segment survives. At a typical top its probability factor is c_m h^m. Its endpoint displacement is the unit orbit dilated by mr, hence its averaged radial coefficient is

    p(r) c_m h^m C₁/(mr)² · A_m(r) dr = 2(mr) f_m(mr) m dr.

[Transfer.endpoint](Transfer.lean) proves the integral change for arbitrary shell tests on finite bands with lower endpoint zero. With σ=(mr)² this is precisely the smooth target. The absolute bounds below justify expectation. The same random matrix is used in all powers. Adding the deterministic M₁ contact preserves polynomial equality by the binomial theorem. No analytic functional calculus or inversion by resumming random powers follows.

**Independent numerical checks.** [check.py](check.py) integrates the orbit formula against the radial Laplace transform for unit mass at four frequencies for each m=1,…,6. The [first run](first.log) failed at m=3 from a missing factor 4^(m−2) in converting the power series to Bessel form. The corrected factor multiplying J_{m−2}(s) is (2s)^(m−2), as follows from the series above. All [24 checks](check.log) then pass at relative 10⁻⁷. The same file enumerates all sign subsets through m=9. Independent signs including the final edge instead give zero mean for the full product and lose the m≥2 response. Z3 rejects paths longer than their label bound for m=1,2,3,6.

## Absolute moments, including the sum over branches

The [noise proof](noise/README.md) gives the ordinary count bound, the failure of the first choice at m=2 and the q<(4+√7)/3 common threshold for the three tested moments. Here is the extension to all fixed powers. Fix a compact past window of coordinate depth D. On any contributing timelike edge r≤D, and the [hyperbolic packing bound](../LAW-0215/shells.md) gives at most C_D/r² choices of direction for that edge, uniformly in orientation. A supporting complete chain may extend beyond the window. Counting directions uses only the observed edge.

For m=1 the eligible primitive null and timelike counts at r≤D are bounded by binomial variables with O_D(r⁻²) trials and retention h. Their first two moments times the squared weights are integrable in both designs by the exponents in the noise proof. For r>D only nulls contribute with bounded multiplicity and weight O_D(1+r²). Both spacing laws integrate r⁴ in their tails.

For m≥2 count the pairs of length-k paths into a fixed top (k≤m), revealing their supporting segments in reverse order from this vertex. Ignore color restrictions for an upper bound. Each new segment must meet the current anchor. There are ≤m+1 choices of anchor position. If no other site is known, its m new sites must all survive independently, costing at most C_D(m+1) h^m/r² in total. If another site is known, choose that site and both positions. The direction is uniquely fixed. This costs at most (1+2km)(m+1)² choices with no further probability required. This is a count of candidate lists weighted by the probability of retaining their union, so there is no conditioning on failed searches. Only ≤2k segments are needed. Since h^m/r²≤1, the expected path count squared is bounded by a polynomial in m for fixed k. The same argument bounds the first moment. For local labels also retain the necessary top label probability ≤[m(m+1)²]⁻¹. More strongly, the first segment requires **all** its labels with probability c_m, independent of thinning. Use this latter factor for either design.

For 0<r≤D the formula and |Φ_m|≤1 give

    |A_m| ≤ C_D^m m^C c_m⁻¹ r^e,    e=−3 (first) or m−7/2 (revised).

Here factorials absorb m^(2m) up to an exponential and polynomial, and h≥const_D r^γ with γ=2 or 1. Taking a k/m or 2k/m power leaves only a polynomial in m at fixed k, including c_m⁻¹ to that power. The first segment's factor c_m makes the branch sum converge. At small r the first design has absolute first-moment exponent 2−3k/m. In the borderline k=m case keep the first-segment factor h^m/r²=O(r^(2m−2)), since no other site was yet known. This restores integrability. For the second design, the second-moment exponent is 5/2+2k(m−7/2)/m≥−1/2. Thus even the sum of absolute path weights in a row of every fixed power has finite second moment. At a top only one branch can be active, so no interbranch cross terms are missing.

## Where it breaks

At a timelike endpoint every averaged two-step segment passes through its midpoint. A localized field insertion can see that, as does a Wilson phase around the path. [The probe audit](probe/README.md) gives a finite test and a broader common-lattice exclusion. In one fixed top preparation, a finite label also stops propagation after finitely many hops. Agreement of annealed polynomial responses cannot be promoted to autonomous unitary dynamics, thermal equilibrium or typical long-run behavior.
