# What ergodicity excludes, and what it leaves open

[Review extension](review-plan.md) · [Agent B #473](https://github.com/prabhatg/no-time-physics/pull/473) · [Layer proofs](Layers.lean) · [Fixed-law budgets](order.md)

## Independent scale superposition

**A/P.** This is Agent B's lemma. Superpose countably many independent copies of the hard chart at fixed dilations rᵢ>0 with independent retention hᵢ. Put uᵢ=hᵢ/rᵢ⁴, U=Σuᵢ finite and positive. Local finiteness follows by finite mean. The independent product is mixing by approximation by finite-coordinate functions and each component's mixing. The expected number of exact null cross-pairs in any two bounded boxes vanishes by product intensity. Countable exhaustion therefore confines each path to one component. At a typical site the component probabilities are uᵢ/U. The [parent all-pairs bound](../LAW-0218/mixture.md) with constant D<927 applies to the long-depth strip 0<A≤s. Existence probability P satisfies

    U P(s) ≤ D s Σ_{rᵢ²≤2s} uᵢ³ rᵢ⁴ ≤ 4D s³ Σ_{rᵢ²≤2s} uᵢ³.

[Layers.cube, bound, tail and little](Layers.lean) prove cubic summability, the summed majorization and convergence of P(s)/s³ to zero along every positive null sequence by dominated convergence. The Palm, support and conditional packing premises are analytical. Thus infinite-resolution finite-noise propagation fails even if all components are available. For independent superpositions of arbitrary height laws, apply [the octave bound](order.md) componentwise. Their total budget is at most B ΣZᵢ^(5/2)/ΣZᵢ ≤ B(ΣZᵢ)^(3/2). The sharper o(s³) uses hard bands.

The reasoning does not follow from ergodicity alone. In a mixture, conditional charts have no cross-pairs either, but their density coefficients need only be integrable over preparations. They need not be bounded, in contrast with a summable sequence. The LAW-0218 construction exploits precisely this distinction.

## A continuous local scale field cannot replace the global draw

**A/P.** Suppose r(x)>0 is a jointly measurable scalar field on the entire continuum, stationary with Lorentz-invariant finite-dimensional laws. Encode it by Y=r/(1+r). Let d(v)=E|Y(x+v)−Y(x)|. Stochastic continuity makes d continuous at zero. In fact joint measurability suffices under stationarity. Average the expected difference over a unit cube. For each realization restrict Y to a slightly larger cube and use continuity of translations in L¹, obtained by approximating an integrable function by continuous compactly supported functions. The integral tends to zero, and bounded convergence removes the realization. By stationarity this integral in expectation equals d(v) for small v.

A boost rescales any fixed nonzero null displacement by any positive factor. Thus d is constant on each open null ray and [Layers.frozen](Layers.lean) forces it to vanish there. Every displacement is a sum of two signed null vectors, by decomposing its time and parallel spatial part into t±x. The triangle inequality then gives d=0 everywhere. All deterministic evaluations agree almost surely in each finite list. Fubini makes the field constant almost everywhere in spacetime per realization. Under translation ergodicity that constant is deterministic. The same argument applies to any finite bounded encoding of a continuous scalar scale. Lorentz invariance of a random vector field in a specified gauge is a different hypothesis.

**Important exception.** A jointly coupled order could assign exceptional values on its own random countable set. Such values are invisible at deterministic continuum locations. Continuity of sample paths would exclude that exception, as would sampling independently of the field. Merely measurable marks on events, generalized fields, or a random measure singular with respect to four-volume are still viable directions.

## An arithmetic-free necessary test at one incoming edge

**Exploratory A/P.** Assume finite ordinary second moments and nonzero finite incoming null sheet coefficient c, as in the [pair disintegration](../LAW-0218/records/README.md). Condition on a typical incoming null arrow with its middle at the origin, normalize the increment to (1,0,0,1) by a rotation and boost. The conditional law of the remaining configuration is invariant under the little group of this arrow. This follows by disintegrating the invariant marked edge measure on a transitive orbit using Haar measure along the stabilizer. Equivalently lift the edge measure to the Lorentz group by averaging over its frame fiber with stabilizer Haar measure. In a co-moving frame its product with the remaining configuration is left invariant on the group coordinate, hence factors by Haar uniqueness. Right invariance under a change of frame gives the stated little-group invariance. The null stabilizer is Euclidean motions of the transverse plane and is unimodular.

For a future outgoing arrow with positive A let d=A/2, and use transverse z∈ℝ². Its spacetime coordinates in that frame are

    ( d(1+|z|²)/2, d z, d(|z|²−1)/2 ).

The null rotations act by z↦z+w. Indeed they fix the minus coordinate d, shift the transverse part by dw and add twice the transverse dot product with w plus d|w|² to the plus coordinate. This preserves the quadratic form. [Chart.shear and tile](Chart.lean) check the null identity and the window bound. Let bⱼ be the conditional probability of any outgoing point in one fixed unit z square and A∈(sⱼ/2,sⱼ]. It is the same for every translated square. The original depth bands [1,2] require outgoing time ≤4 after normalizing the incoming ray. Thus |z|²≤32/sⱼ. At most 196/sⱼ unit tiles suffice. The expected number of incoming arrows in the original band is 3πc. Consequently by two union bounds

    Pⱼ ≤ 588π c bⱼ/sⱼ,
    Σ sⱼ³/bⱼ ≤ 64·588π c E[V²].

This needs no third moment, lattice or thinning assumption. In particular bⱼ=O(sⱼ³) is fatal, and even bⱼ=O((j+1)sⱼ³) is too small. It converts the challenge into a shrinking-short-leg statistic of a stationary transverse process. We have no derivation of this upper rate from just an ordinary 7/3 count moment. Ergodic decomposition alone does not control such conditioned marks. A universal ergodic exclusion and an exact finite-noise ergodic counterexample both remain open.

## Limits of a finite register

**A/C.** The [mixture three-step recovery](../LAW-0218/variance/README.md) uses unbounded gain. This is necessary on its selected family even with unlimited memory. Restrict its adjacent squared chords A,B and total C to A→0, B∈[1,1.1], C∈[2,2.1]. These open shapes have positive continuum measure. For instance fix the middle depth at one and the other depths at one. The first and middle arrows nearly align, the last makes B≈1.02 and C≈2.04. Small neighborhoods at positive A work. In the density formula r is comparable to √A, k≤4B/A and m≤4C/A by the height band. The [primitive shear sum](ratio/README.md) gives Σρ(k)=O(1/A). The number of m is O(1/A). Heights are bounded and the r integral of p(r)h(r)³ costs O(A^((α+4)/2)). Including the 1/(ABC) factor gives

    D₃(A,B,C) ≤ const · A^((α−2)/2) = const · A^(1/4).

Any uniformly bounded net gain times this raw density tends to zero, while the joint target density relative to three bare sheets is 1/(2π)³. Three finite-norm updates and a bounded readout with a finite number of channels give bounded gain per path. No such implementation on these selected paths can work at arbitrarily fine resolution. This leaves different path selections and off-site theories open. Even the two-step law needs gain growing as A^(−3/4) on the selected mixture. No finite classifier of saturation from the retained order was found.

For a finite range the [fourth-step rational veto](ratio/README.md) tests the older mixture at fixed gain. It also yields a strict exclusion on the new finite chart. In a time-one window each positive chord has integer product ≤H²/2 since heights are ≤H. The rational denominator is ≤H⁴/4. Choosing the veto denominator at least that large removes every chart path while retaining at least 43/64 of the continuum. This requires extreme external ratio accuracy. It is independent of stored path history.

## A finite scale assignment

The [survey](scale/README.md) supplies a separate causal calibration for the older mixture. For a supplementary octave reading choose a uniform independent grid offset in log₂ r before a launch. Conditional on true and estimated r, random-grid misclassification probability is at most min(1,|log₂(r̂/r)|). On the good survey event it is below .00492 by the .34% relative error bound. Including survey failures for j=1 gives less than .00493 conditional on a bin hit, using the stated 10⁸-side survey. This exploratory bound presumes the offset does not select hits. A fixed boundary with r arbitrarily close to it has no such guarantee. Unknown losses and uncalibrated four-volume remain obstructions.
