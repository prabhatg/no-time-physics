# Independent visible-sector test on the tetraquadric

**REFUTED in the following family.** The LAW-0160 geometric pair cannot simply be inserted into an otherwise split SU(5) construction or placed opposite five visible lines on the two-pair polarization ray. Even granting any required descent and stability, the three-family candidates left by anomaly and chirality constraints have zero tree-level up Yukawa under the no-exotics assumption. On the inherited sign shape every one also fails the light-Higgs count.

**VERIFIED scope.** Take the smooth hypersurface of multidegree (2,2,2,2) in four projective lines with the free order-two sign action. Use E from the [LAW-0160 geometric example](https://github.com/prabhatg/no-time-physics/blob/a9291f4412fd82b9099aba4acad0374b2b6ef2fd/campaign/agent-a/studies/LAW-0160/geometry/README.md), an extension of L⁻¹ by L with L=(−1,−1,1,1). Take the visible bundle V either as n lines with E hidden, or as E(A) and n−2 lines with E incorporated in the visible sector. The latter counts A twice in c₁. Require c₁(V)=0, all summands of slope zero, the standard index-one Chern budget, and rank n=4 or 5. Allow arbitrary integral charges and line characters. Extra polystable sectors are absent or have effective c₂. Nothing here proves impossibility for genuinely nonsplit visible sectors away from these walls, other fluxes, or the full Kähler cone.

## Topology and an open exclusion

**VERIFIED.** The four hyperplanes generate the Picard group on the cover. Triple products are 2 on distinct generators and zero otherwise. Thus c₂(TX) pairs to 24 with each generator. For an integral line w, let S be its coordinate sum. The holomorphic index on the cover divided by the deck order is
$$
I(w)=S+\sum_{i<j<k}w_iw_jw_k.
$$
For the extension use the sum for A±L. Choose chirality I(V)=−3. Conjugating the whole visible bundle reverses the convention. For any even S the number of odd entries is 0,2 or 4, so the third elementary symmetric function is even. For the rank-four twisted block the two roots A±L agree modulo two, and the two remaining lines agree modulo two by c₁=0. Thus the cover index is divisible by four at **every** polarization in that case.

**VERIFIED.** Let w run over the visible lines with the twisted block replaced by A,A where applicable. Define B=∑S² and F=∑‖w‖². In either case E contributes 4 per hyperplane to the overall c₂ cost beyond the w list. Indeed −L² pairs to 4, and terms cross-linear in A cancel. Pair the anomaly inequality with H=(1,1,1,1) to get 2(F−B)+16≤96. Write κᵢ=J²·Hᵢ, normalize its mean to one and put ε²=∑(κᵢ−1)². From common slope zero, B≤ε²F by Cauchy–Schwarz. An odd total index requires some S odd and B≥2 by tracelessness. Hence ε²≥1/21. This excludes an open set of arbitrary polarizations. At J=(10,10,11,11) the ratio of paired slope weights is 341/320 and ε²=1764/436921, well inside the excluded region. Here every S is actually zero by the quantitative bound. Paired coordinate sums also vanish since a nonzero first pair sum would have magnitude at least 320 while F≤40. Thus each index vanishes there.

## No degree cutoff on the two-pair ray

**VERIFIED.** For J=(1,1,t,t), t>1, the ratio of the first to the second pair of slope weights is (t²+2t)/(1+2t). An irrational ratio forces both pair sums zero. Otherwise write the reduced ratio M/N>1 and set x=w₁+w₂=Nk, y=w₃+w₄=−Mk, u=w₁−w₂, v=w₃−w₄. Tracelessness gives ∑k=∑u=∑v=0. For odd total index M,N cannot both be odd and ∑k²≥2. Pairing c₂ with all four nef divisors separately gives
$$
\sum [u^2+N(2M-N)k^2]+2N|\sum kv|\le40,
\qquad
\sum [v^2+M(2N-M)k^2]+2M|\sum ku|\le40 .
$$
Indeed the contribution of w to the j-th cost is −2 times the sum of pair products omitting j. Taking each paired sum plus the absolute difference yields these inequalities. Hence N(2M−N)≤20. Only (M,N)=(2,1),(4,1),(6,1),(8,1),(10,1),(3,2),(5,2),(4,3) remain. Their M²−MN+N² are nonsquares, excluding all rational t. A negative k² coefficient in the second bound is handled by reserving the maximum remaining k² permitted by the first bound, never by truncating v.

**VERIFIED enumeration.** [Code](enum.cpp) treats A first when present, then sorts remaining lines lexicographically by (k,u,v). The [log](enum.log) columns give M,N,n, insertion flag, then counts after topology and anomalies, index, nonpositive individual V indices, nonpositive exterior-block indices for rank five, and exclusion of trivial line summands. The first counts include k=0 configurations that repeat across rays. These cannot survive the index gate. [CSV](survivors.csv) gives M,N,n,flag, then four integers per summand with A listed once. The [independent checks](verify.py) recompute all retained costs directly from roots, including the extension correction. A preliminary assertion counted 8 instead of 4 for E on one divisor. The paired bound in the original enumeration was correct. The assertion was fixed.

## Which physical constraints fail?

**VERIFIED under the split SU(5) assumptions.** A conventional order-two Wilson element diag(+,+,+,−,−) preserves the color and weak subgroups. Both deck characters occur in the ten and the five. Thus a nonzero H²(V) supplies an anti-ten component. A nonzero H²(∧²V) supplies an up doublet or a colored triplet. Exactly one up doublet and no triplet require h²(∧²V)=1 upstairs. An equivariant block of positive index necessarily contributes in both characters by freeness and the holomorphic Lefschetz formula. At a polystable slope-zero point the degree-zero and degree-three trivial contributions cancel in the index. This justifies the nonpositive-index filter for every direct block, grouping identical summands if necessary.

**VERIFIED.** There are eight remaining rank-five signatures with E visible and sixteen with E hidden. In each the entire net ten index comes from one line. If there are no anti-ten states all ten classes must therefore be in that line. Their cup product into ∧²V is identically zero since a line wedges with itself to zero. The up Yukawa has rank zero. Independently the split charges of two copies of this line cannot be those of any exterior pair modulo the common determinant. The charge vector 2eᵢ−eⱼ−eₖ sums to zero so a multiple of the positive determinant vector would have to be zero. The unique chiral line occurs only once. Dressing with arbitrary neutral singlets cannot change this arithmetic. Charged VEVs changing the split wall or nonperturbative violations are outside the test.

**VERIFIED further test at the inherited sign shape.** [pairs.py](pairs.py) reads the sign equation from [deck-input.log](deck-input.log), copied from LAW-0160. For each line w compute ambient multiplication P from degree w−(2,2,2,2) to w on each cohomology. On a projective line of degree d the exponent of the second coordinate ranges from 0 to d for H⁰ and d+1 to −1 for H¹ in the Laurent basis. Multiplication is coefficient convolution followed by retaining allowed exponents. The hypersurface Hⁱ dimension is the cokernel dimension at i plus kernel dimension at i+1. For an extension of B by A the H² bounds are
$$
\max(0,h^2(A)-h^1(B))+\max(0,h^2(B)-h^3(A))
\ \le h^2(E')\le h^2(A)+h^2(B).
$$
Apply these also to E twisted by each other line, adding det E(A)=O(2A) in the exterior square. [All cases](pairs.log) have equal upper and lower bounds for the exterior square.

| Family | Count | h²(V) | Possible h²(∧²V) across cases |
|---|---:|---:|---|
| E visible | 8 | 3–6 | 3 or 7 |
| E hidden | 16 | 0 | 3, 9 or 17 |

**REFUTED.** The required light pair and absence of triplets on this shape. The calculation does not require actual realization of the projective deck lift for E in a visible block, since even granting a consistent decomposition did not rescue these dimensions.

**VERIFIED rank-four caveat.** The split rank-four line case leaves 244 screened vectors. One ordinary order-two Wilson holonomy in Spin(10) cannot break it to just the desired gauge algebra. Its image in SO(10) is an orthogonal involution with even-dimensional negative eigenspace. Its Lie centralizer is so(p)⊕so(10−p) for even p, of dimension at least 21, larger than the target dimension 13. The inherited two independent order-three weights are unavailable. **UNRESOLVED** More general structure groups, projective gauge embeddings, other slopes and recombined nonsplit bound states. A directional obstruction in the hidden sector does not imply a visible particle coupling is fixed.

**VERIFIED replay.** Run `bash replay.sh` here with g++ 14.2.0, Python/SymPy/Z3 and Lean 4.19. The [forecast](design.md), [open bound](follow.md), [pair test](pair.md), [244 Z3 checks](verify.log) and [eight Lean checks](Screen.lean) are retained. The formal statements cover arithmetic reductions only, not completeness of C++ enumeration, cohomology, polystability or physical spectrum.

**VERIFIED stronger budget for the new five-extension shape.** If all five factors are in the hidden E₈ and the visible sector is a slope-zero sum of lines, the preceding summed bound becomes F−B≤8. Odd quotient index then requires ε²≥1/5. At (10,11,11,11) the weights are proportional to (33,31,31,31) with squared normalized deviation 4/1323. Thus even the new full-rank example cannot simultaneously accommodate three families of this split type at the displayed polarization. This additional test uses no shape or degree cutoff. See [the arithmetic checks](../Visible.lean).
