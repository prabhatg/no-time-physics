# Can the entire normalized inverse response be shared?

[Independent plan](plan.md) · [Lean](Mixture.lean) · [Exploration](explore.md) · [Witnesses](witness.log) · [Replay](replay.sh)

**No, even after an arbitrary constant change of momentum units.** This tests a stronger premise than agreement of the two crossing locations. Only four spacelike values of the [LAW-0213 mean order inverse](../../LAW-0213/order/README.md) suffice. The experiment proposed here is a comparison of model functions. Its very small discrepancy is not a measured violation.

Set Z=L²Q>0 and U=1−X. A positive normalized gravity spectrum gives U(Z)=∫Z/(t+Z) dμ(t), where μ is a probability measure on t≥0. Absorb any positive common conversion into t. The comparison requires a fixed order operator, a common soft normalization, and no extra polynomial contacts. Drop the photon constraint, all species assignments, and the rule connecting intensity to stress. Take the mean order prediction X=D/Z=1/F from the [inherited expansion](../../LAW-0204/wave/README.md).

## Four readings

**Proved in Lean.** [Mixture.square and four](Mixture.lean) show that every such gravity response satisfies

    98 + 363 U(1) − 2738 U(2) + 5547 U(3) − 3267 U(4) ≥ 0.

Indeed the combination on a single spectral point is 2(6−20t+7t²)² divided by (t+1)(t+2)(t+3)(t+4). The integrated result takes measurable integrable kernels as hypotheses. Their values are between zero and one, even for a spectrum with infinite moments.

**Certified in Arb conditional on the analytical mean expansion.** Dividing by 11915, the sum of absolute reading coefficients, gives −.00001731737832079 for the order and +.00004236356733209 for the equally weighted two-point gravity control at t=1,3. At least one absolute X discrepancy must exceed .000017317. Arbitrary correlated errors are allowed in this maximum norm. An exact shared response even on any open positive interval would imply agreement at these four points by analytic continuation. Both functions are holomorphic for Re Z>0 by dominated integration on compact subsets of the half-plane using respectively the Stieltjes and [Laplace](../../LAW-0213/order/README.md) representations. This last continuation argument is analytical and does not transfer finite-error bounds between intervals.

## How well can a positive rival actually fit?

**Certified, exploratory.** Minimize the largest absolute error on Zᵢ=i Z_max/N, i=1…N, over all such spectra. The first two rows have matching upper and lower certificates within 10⁻⁴⁰ before display rounding. A second mesh at (i+.5) Z_max/(N+.5) tests sensitivity. Entries in its column are lower bounds only.

| N | Z_max | Minimum absolute error, rounded | Rival atoms | Shifted mesh error exceeds |
|---:|---:|---:|---:|---:|
| 4 | 4 | 1.731861769675×10⁻⁵ | 2 | 1.74037×10⁻⁵ |
| 8 | 1 | 4.966590312796×10⁻⁹ | 4 | 3.85030×10⁻⁹ |
| 28 | .098 | >1.17676×10⁻²⁶ | No upper claim | 8.28627×10⁻²⁷ |

The last window is inside the range up to 4(.15678529349682)² used by the earlier paired diagnostic. Its readings are additional points. The first two rivals show why a failure of exact equivalence can coexist with an excellent finite-precision fit. They are abstract spectral measures, with neither a compulsory photon term nor a particle realization.

For a polynomial P of degree N/2 and N even, define

    R(t)=P(t)²/∏ᵢ(t+Zᵢ) = C + Σᵢ kᵢ Zᵢ/(t+Zᵢ),
    C=leading(P)²,    kᵢ=P(−Zᵢ)²/[Zᵢ ∏_{j≠i}(Zⱼ−Zᵢ)].

[Exact rational checks](witness.py) multiply by the denominator and test N+1 distinct integer arguments, sufficient for degree ≤N. [Mixture.finite and margin](Mixture.lean) integrate the nonnegative expression and bound error from below by −(C+ΣkᵢU_order(Zᵢ))/Σ|kᵢ|. This is a bound on every positive competitor and does not require identifying all admissible measures.

The [initial scan](probe.log) includes t^s P² for s=0,1. It sought a negative direction by solving for the final Schur pivot of the resulting quadratic form. No certificate appeared through 16 readings at Z_max=.1. Absence of output is inconclusive. The [extended search](more.log) instead minimizes the normalized form by a generalized eigenvector, since the sign of each residue apart from zeros is predetermined. This was prompted by the first results. The eigenvectors only propose integer polynomials. Their roots and a linear fit propose positive atomic rivals. [witness.py](witness.py) verifies the exact integer identity, rational atom masses and weights, and recomputes each bound in Arb. See [full data](witness.log). No optimality of the mesh is claimed.

The shared input [mean.py](mean.py) is copied from LAW-0213. The expansion and two-step tail bound are inherited, not a second derivation of that operator. The calculation uses an infinite-volume ensemble mean with calibrated Fourier momentum. Both durations and lengths enter through background geometry. A fundamental metric preserving the same records remains allowed. The retained rivals predict alternating residuals on the finite probe grid. Extra contact terms, a momentum-dependent remapping or a different order operator require new tests. Run bash replay.sh with the parent's Python environment, Lean 4.19 and initialized Mathlib.
