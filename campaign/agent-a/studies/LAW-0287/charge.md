# A unit electric phase with blocked individual motion

## Plane parity

Sum the normal component of force over one coordinate layer. Tangential links contribute zero. Every crossing link has normal step ±1, so the two adjacent cut sums of tension agree. The incident sum in the layer is their sum plus twice the internal tension. It is even. Multiplying the center constraints gives **even total matter occupation on every coordinate plane**. Moving one center-odd particle between distinct sites with all other occupations fixed violates this in at least one direction. Arbitrary dressing by the given tensions cannot help. This conclusion holds on odd as well as even tori. The [Lean theorem](Planes.lean) starts from the cut balance and the incidence sum. [Z3](checks.log) verifies the parity contradiction with unbounded integers.

This result depends on which links carry the parity. Assign parity to just one axial copy and a (+1,−1) shift on parallel copies has zero force and zero stress but flips the two endpoints. A single dressed hop is then possible in an allowed background. This rival breaks copy equivalence. In the original assignment a co-located charged and neutral pair could hop directly as a singlet if allowed by the Hamiltonian. The prohibition concerns individual motion.

## Shortest winding

Use the four-species preparation in [the model](model.md). A common center cut gives two signs per crossing and is invisible. A relative electric phase counts a only. A closed path must restore every diagonal tension. Each face has a private diagonal whose odd changes occur precisely on pair moves through that face. Vacuum moves are even there. Thus the total number of pair moves across each x cut is even. If a winds once, the reference pair must wind an odd number of times. At least L x steps of each pair are necessary. This count uses fixed y separation. It applies to the stated hopping terms, not to every Hamiltonian allowed by the constraints.

The first pair goes forward around the circle and the second goes either way. For each face the two signs of w must be opposite, giving two choices. Any interleaving works. At every prefix there is at most one uncanceled shift per face, so shared perimeter links have magnitude at most two. The winding +1 coefficient of the diagonal return amplitude from the aligned zero-tension preparation in the small-β expansion starts with

$$2^{L+1}{2L\choose L}\frac{(\beta h)^{2L}}{(2L)!}
=\frac{2^{L+1}}{(L!)^2}(\beta h)^{2L}.$$

The [independent recursion](winding.py) counts these paths using residual face shifts. [Results](winding.log) are exact at L=5,6,8,12. The exponential dwell factor is essential at finite β. As a positive subset, move both pairs successively on each face with canceling shifts and either order. At most one shift is live, costing 3J, so its contribution is at least $4^L e^{-3\beta J}(\beta h)^{2L}/(2L)!$. This is an unnormalized matrix element.

Pinning the reference eliminates all odd winding. Charging c as well eliminates every odd total harmonic. A second harmonic is possible by double traversal with canceling signs. The first harmonic in the actual test measures a composite with one electric charge and even total center parity. It does not diagnose spin ordering.

## Full relative free energy, later test

Trace over the whole constrained sector with both +y pairs on the same two layers, one particle per species and fixed internal components. Write Z(θ) for the trace of the exponential. For fixed β>0 the real Fourier coefficients are nonnegative by expansion in off-diagonal paths with positive dwell weights. The witness gives Z(0)>Z(π)>0. Let A be the same Hamiltonian with x hopping disabled, B(θ) the deleted hopping with sign chosen so H=A−B. Each row and column has absolute sum in B at most 8h, from two pairs, two directions and two shifts. Set $Z_*=\operatorname{Tr}e^{-\beta A}$.

* A preserves the two x coordinates, while B changes one. In an eigenbasis of A with those coordinates fixed the diagonal of B vanishes. Scalar Jensen on each vector's spectral measure gives $Z(\pi)\ge Z_*$.
* In the Duhamel expansion about A, all terms with fewer than 2L factors of B are identical for phases 0 and π by the cut proof, including arbitrary intervening A evolution. The absolute value of each integrated order n is at most $Z_*(8\beta h)^n/n!$. Indeed use trace Hölder with exponents β/s for each positive interval s of A evolution and operator norms for B. The simplex has volume βⁿ/n!.
* Consequently the dimensionless free energy satisfies

$$0<\log[Z(0)/Z(\pi)]\le\log\left(1+2\sum_{n\ge 2L}\frac{(8\beta h)^n}{n!}\right).$$

At βh=1/8 the tail is bounded by $(2L+1)/[2L(2L)!]$. [Arb](thermal.log) encloses this relaxed upper expression, giving the following outward-rounded intervals for the actual answer.

| L | Common twist | Relative cost | Shortest +1 words from fixed preparation |
|---:|---:|---:|---:|
| 5 | 0 | (0, 6.063×10⁻⁷) | 16,128 |
| 6 | 0 | (0, 4.524×10⁻⁹) | 118,272 |
| 8 | 0 | (0, 1.016×10⁻¹³) | 6,589,440 |
| 12 | 0 | (0, 3.358×10⁻²⁴) | 22,152,445,952 |

Fixed finite βh gives a factorial envelope with log upper bound −2L log L + O(L). This excludes asymptotic growth without fitting censored values. No central estimates or sampling errors are available and the common zero cannot identify a scaling exponent. Particle density tends to zero. The result cannot be extrapolated to fixed density, β growing with L, or spontaneous symmetry breaking. No absolute length can be matched to a frame or the inherited 3.09214-layer strip.

## Rival with the same leading hopping

At small h/J the two time orders and two signs on a single square contribute −4h²/(3J) to the effective matrix element translating a quartet, through states of energy 3J. This is second-order degenerate perturbation about zero tension. A direct four-body translation carrying that amplitude fits the same leading hopping and the same vacuum stress. At short imaginary time τ it gives 4τh²/(3J) where the mediated amplitude starts at 2(τh)². Resolve the six changed bonds or the initial time dependence. The direct move violates the 2L rule with no change to the Gauss laws. Neither mechanism amounts to a mobile elementary spinor or a calculation of QCD confinement.
