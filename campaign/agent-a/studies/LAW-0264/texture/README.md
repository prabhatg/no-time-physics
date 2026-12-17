# A vanishing entry and a vanishing projection are different tests

Agent B [#566](https://github.com/prabhatg/no-time-physics/pull/566) asked if a Dirac mass matrix can have one light pair with unit winding and no linear onset without setting a renormalizable entry to zero. **Yes for the literal entry test. No for generic independent coefficients allowed by PQ.** An affine three-pair example cancels the allowed projection using nonzero entries. The cancellation is exposed by a basis change. This is an internal adversarial check using the parent's conventions.

[Design](plan.md) · [Z3 queries and exact algebra](search.py) · [Records](results.log) · [Replay](replay.sh)

## What is counted

Use n left Weyl fields and n partners in conjugate gauge representations. All species on a given side have identical gauge charges and the same parity. One complex Φ has PQ charge +1. Write t=Φ/f, q=t*, and define wᵢⱼ=aᵢ+bⱼ where physical left and right charges are −aᵢ,−bⱼ. A positive w gives tʷ and a negative w gives q⁻ʷ. At w=0 the leading entry is bare. The exhaustive finite scan includes every complete matrix of weights in {−2,−1,0,1,2}. Distinct coefficients are independent. Extra factors of |t|² never lower the leading allowed degree.

Every determinant permutation has net winding W=Σa+Σb. A Dirac mass is a singular value and does not by itself carry a complex phase. Require n−1 massive pairs at t=0. Then in an origin basis with invertible heavy block, its determinant stays nonzero on a small disk. The single complex light Schur complement carries the winding, and the product of the other singular values tends to a finite nonzero constant. This makes the light onset test unambiguous. Require a nonsingular vacuum. This holds generically when a full allowed permutation exists. Additional zeros elsewhere along a path are a separate test.

**General argument.** With independent entries the generic bare rank is the largest matching among edges w=0. Indeed each minor monomial uses a distinct set of coefficients. A matching of n−1 bare edges leaves one unused row and one unused column. Their weight must be W. For W=±1 this is a permitted renormalizable Yukawa. Its determinant term of degree one cannot vanish as a polynomial in independent entries. This works at every n, even with large charges outside the scan, provided all bare and unit entries permitted by PQ are available. In a fixed tuned matrix of actual bare rank n−1, any nonzero bare cofactor likewise identifies a unit entry whose independent perturbation restores the slope.

The same conclusion follows for a compact internal symmetry acting linearly and unitarily within each species space, taking Φ to a phase times itself and preserving the bare mass term. The left and right null lines are invariant, and their orthogonal complements are invariant. The Schur complement transforms as the bilinear coefficient on those lines because intermediate heavy transformations cancel. If a unit-winding coefficient t|t|²ᵏ on the null lines is invariant together with the bilinear, stripping |t|²ᵏ leaves the same transformation law. Embed the resulting linear coefficient by zero on the invariant complements. This gives an allowed independent microscopic deformation. A larger scalar multiplet, additional breaking spurions, holomorphic restrictions or dynamics correlating independent invariant operators change the question. This argument concerns permission to write the term. It gives no universal lower bound on its radiative size.

## Solver checks

Sort both charge lists and set a₀=0 by a compensating shift of b. For a complete in-range texture, 0≤aᵢ≤4, −2≤bⱼ≤2 and max a + max b ≤2. Z3 blocks every resulting canonical matrix. An independent Python product enumeration agrees exactly. Labelled counts restore permutations of both sides, accounting for repeated charges.

| Property | 2×2 canonical | 2×2 labelled | 3×3 canonical | 3×3 labelled |
|---|---:|---:|---:|---:|
| All weight matrices | 35 | 85 | 126 | 1001 |
| One bare null | 14 | 40 | 30 | 330 |
| W=1, one bare null | 4 | 12 | 9 | 105 |
| Same with a degree-one path | 4 | 12 | 9 | 105 |
| Same with a degree-three path as well | 2 | 8 | 7 | 99 |
| W=2, one bare null | 3 | 8 | 6 | 60 |

The 14 labelled queries give 8 UNSAT (including both final exhaustion checks) and 6 SAT, plus 161 enumerated canonical models. The generic no-linear queries use unbounded integer offsets of either sign. Additional charges outside ±2 can therefore be absent without evading the matching argument. The dimensions here count only charge patterns. No likelihood over couplings is assigned.

A targeted search for a unique linear path alongside a cubic one succeeded for two pairs and failed for three in the complete in-range scan. For instance, the two-pair weight rows (0,2) and (−1,1) give a matrix with rows (1,t²) and (q,ct). The only linear path disappears when the allowed c is set to zero. With two pairs, one nonzero bare mass and only leading monomials through weight two, two cancelling linear permutations cannot also supply a third permutation with higher power. Higher operators allow a further tuned example with rows (1+tq,1) and (t,t). In contrast, the quadratic onset for W=2 already works with rows (0,t) and (t,1), where the leading t² in the first entry may also be added with coefficient other than one. Neither example bounds the full heavy determinant response.

Dropping the unique-null premise changes the inference. Rows (t²,t²) and (q,2q) have W=1, no bare state and two different onset powers. The lighter singular value starts quadratically. This does not give an isolated unit-winding light pair.

## An explicit all-nonzero affine cancellation

Take charges a=(0,0,−1), b=(1,1,0) and dimensionless matrix

    M(t) = [[t, 2t, 1],
            [3t, (4+δ)t, 1],
            [1, 1, q]].

All nine permitted leading coefficients are nonzero near δ=0. Z3 found the positive ordered integers 1,2,3,4 in the upper left block subject to vanishing alternating sum and nonzero determinant of that coefficient block. Direct expansion gives

    det M = t[(δ−2)|t|²−δ].

At δ=0 the two heavy singular values at the origin are √2,√2, so the light singular value begins as |t|³. At t=1 all three are separated, approximately .43100247, .79366399 and 5.84673707. The mass unit can fit the light gap. This example does not impose its vacuum derivative. The [larger constructed chain](../chain/README.md) tests that additional condition.

The common unit left and right null vector is (1,−1,0)/√2. Projecting ∂ₜM there gives δ/2, an allowed linear coupling. The rotation is inside equal-charge subspaces. Changing the fourth coefficient by .01 raises the ratio of light mass to t at t=.001 from about 10⁻⁶ to .005001 in these units. Thus keeping every visible entry nonzero does not remove the tuning.

Run `bash replay.sh` here with [the parent dependencies](../requirements.txt). Matching and symmetry statements above are analytical. Z3 addresses the stated structural conditions and integer example. SymPy checks exact determinants and bounds real squared singular values by polynomial root isolation.
