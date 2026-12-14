# Bicubic obstruction calculation

**VERIFIED inputs.** Use the free simultaneous rotation and opposite phase action on the (3,3) hypersurface of LAW-0158. The [shape and map](geometry.py) use [orbit order](bench.py) and trial(0) in [screen.py](screen.py). There are twelve invariant coefficients w₀,…,w₁₁. Fix w₁₁ as a scale locally. No continuous projective generators commute with the deck group, by irreducibility on each plane. The invariant shape basis is the first eleven coefficients. The [independent derivative replay](weak.log) gives
$$
H=(150133,-43394,12368,-33412,36910,51424,24608,13784,-16066,2426,-61374,-17390).
$$
At fixed f the weak equation is H·w=0. At the witness H·w=0 and Δ=bc₁−ad₁=0. The physical differential dh also has map components. Its map part and dΔ have rank two even with P fixed. See the [full derivation and stability checks](https://github.com/prabhatg/no-time-physics/blob/6020e5c4a122720a799f16750d3e3af18dc14afc/campaign/agent-a/studies/LAW-0158/selection.md). Matching H alone cannot establish the physical pairing for a new bundle. A replacement needs its own charged cup products.

## Keeping the original visible map

**VERIFIED, no rank or charge cutoff on the added bundle.** Write V=ker(f:B→C) for the stable rank-four kernel. Add the same split sum D in two adjacent degrees and allow the complex
$$
D \xrightarrow{(u,g)} B\oplus D \xrightarrow{(f,v)} C ,
\qquad fu+vg=0\quad\text{on }X.
$$
Require exactness at both ends and a stable middle cohomology V′ of slope zero at a common polarization with V on the cover. The ambient composition can be a nonzero multiple of P. Since f is onto on X, projection of the big kernel to D is onto. The snake lemma gives
$$
0\to\ker g\to V\to V'\to\operatorname{coker}g\to0 .
$$
Order D by slope. Morphisms go only to equal or higher slopes, and at equal slope only between identical lines, by positivity of the degree of any nonzero effective divisor. Diagonal blocks are constant. If any is singular, a kernel line of a highest-slope singular block lifts into ker g by eliminating the invertible blocks above it. Dually a lowest-slope singular block supplies a quotient line of coker g. Stability of V forces the high slope negative. Stability of V′ forces the low slope positive. This contradicts their order, including when the total kernel has rank four. Thus g is invertible and V′ is V. Dualization gives the transposed result. This excludes arbitrary sizes of this one-sided enlargement. It does not classify simultaneous multi-term resolutions with independent changes of f. The inherited invariant Atiyah map and its Serre pairing are zero by lifting any w at fixed f. All eleven shape and ten old map directions survive this test.

## Changing the bundle through a hypersurface relation

**VERIFIED family.** Drop f. Use A→B→C with A,C lines, C=A+(3,3) in degree, and B six split lines inside their coordinate box, with equivariant maps G,F and FG=λP. This is the full box allowing each summand to participate in the relation on both sides. Terms outside the box, longer relations and higher-rank ends are outside this scan. All arrow sections lift to the ambient product by Koszul and vanishing of ambient line H¹. A single-line descent requires a−b=0 mod 3, from the projective commutator. A non-descending degree in B needs multiplicity divisible by three by taking determinants of the commutator. Use degree-preserving lifts, including all characters and projective triples. The finite group permits equivariant splitting of the slope filtration with split underlying graded pieces by averaging splittings. No need to assume all surviving determinant characters trivial to obtain an exclusion.

**VERIFIED enumeration.** Tracelessness gives ΣB=A+C. Each component a of A satisfies 6a≤2a+3≤6(a+3), hence −3≤a≤0. For a virtual sum of lines B−A−C with zero c₁ use the signed sums
$$
\chi=\tfrac32\sum ij(i+j),\qquad
(c_2\cdot x,c_2\cdot y)=-\tfrac32\sum (j(2i+j),i(2j+i)).
$$
They follow from x²y=xy²=3 and the index theorem. Bound both entries by 36 in the ordinary effective remainder test. Out of 68 degree multisets, seven have χ=−27 and pass the budget. Negating and reversing recovers the conjugate chirality. [Explicit rows](relation.log) and [independent integer solver](tests.log). These counts precede exactness, character, stability and spectrum tests.

| VERIFIED row | c₂ pair | h⁰(B*) | consequence | invariant Atiyah rank at the parent shape |
|---|---|---:|---|---|
| 1 | 9,9 | 18 | fails stability | inapplicable |
| 2 | 18,18 | 11 | fails stability | inapplicable |
| 3 | 27,27 | 4 | ≥5 mirror characters | 0 if admissible |
| 4 | 36,27 | 1 | ≥8 mirror characters | 0 if admissible |
| 5 | 18,18 | 10 | fails stability | inapplicable |
| 6 | 27,36 | 1 | ≥8 mirror characters | 0 if admissible |
| 7 | 18,18 | 10 | fails stability | inapplicable |

**VERIFIED spectrum obstruction on every smooth free shape in this family.** All seven have A=O(−1,−1), C=O(2,2). For K=ker F, H⁰(K*)=H⁰(B*) by H⁰,H¹ of C* vanishing. In 0→V*→K*→A*→0 the middle sections must inject into H⁰(A*) by stability. The latter is the nine-dimensional regular deck module even after a character twist. In rows 3,4,6 the k=4,1,1 trivial-degree summands must give distinct nonzero bilinears in G. The remaining 9−k characters inject into H¹(V*). With the inherited [Wilson sectors](screen.py), Q,u,d,L,e use five distinct characters, plus N a sixth. Even allowing arbitrary twists, at least 5−k Standard Model charged mirror sectors survive. The three net families have therefore not reproduced the original spectrum. This argument is independent of the rank calculation below.

## Why the entire shape tangent lifts

**VERIFIED implication for every realization satisfying exactness and H⁰(V*)=0 in the remaining rows.** If λ=0, hold the ambient complex fixed, since exactness stays open. Otherwise rescale to FG=P. Every invariant first-order change of P is produced by F δG + δF G. This stronger claim concerns the 12-dimensional polynomial space. Modding out rescaling gives all eleven shapes. The invariant connecting homomorphism α and the whole matrix pairing H¹(End V) with α via Serre duality vanish. No choice of normalization or of Δ partner can make the mixed mass block nonsingular. The submersion also allows local holomorphic lifts. These are implications at bundle points, not an existence assumption.

**VERIFIED exact evaluator.** The [two-prime pilot](tangent.log) gives nonzero weak response for every bilinear. The [characteristic-zero test](rank.py) uses the field Q[ζ]/(ζ²+ζ+1). Each trivial-degree summand contributes a fixed bilinear times any complementary (2,2) section, projected to invariants. Each bilinear eigenline is an invertible weighted permutation matrix. Row 3 has four distinct such contributions. Rows 4,6 each have one and a projective triple. All cases have two additional summands whose products are x-cubics times y-cubics in mutually inverse characters. The endpoints must have the same character relative to the invariant defining section when λ≠0.

**VERIFIED triple analysis.** For row 4 the three components of G from the projective triple are quadrics in y. The two copies of the irreducible three-dimensional module of the specified central weight have bases yᵢ² and yⱼyₖ for cyclic (i,j,k). This follows by diagonalizing phase and cycling the basis. Thus the net is zero or spanned by yᵢ²+t yⱼyₖ, including the cross-only limit. If they have a common projective zero at finite t, no coordinate vanishes and multiplication gives t³=−1. Else the regular complete intersection ring has Hilbert series (1+s)³ by the Koszul resolution. Its degree-one times degree-two multiplication into degree three is perfect by complete-intersection duality. Equivalently, the self-dual Koszul resolution has one last summand in degree six, giving one socle generator in degree three. Net multiples fill the kernel of reduction. In the quotient, multiplying the full-rank bilinear by arbitrary degree-two x polynomials times degree-two y classes fills all cubic x polynomials times the socle. Averaging gives the invariant result. Row 6 exchanges planes. The four exceptional nets per plane and zero net are evaluated separately.

**VERIFIED cubic test.** The cubic representation of each plane has a two-dimensional trivial space and eight other eigenlines. For each set of k=0,1,2 distinct nontrivial characters with nonzero cubic products include the corresponding k full tensor lines in the tangent, since scaling one factor varies the product. Ignore unused columns, which can only help. Write B₀ for this span plus the earlier fixed-G contributions. The only further products needed to represent P are at most 2−k rank-one tensors in the trivial 2×2 sector. The [7,659 tests](rank.log) count support cases including overestimates, not inequivalent bundles.

- **VERIFIED** If dim B₀=12 the test is complete. If P is outside the possible span even granting the entire trivial sector when available, discard the case.
- **VERIFIED** In the remaining codimension-one cases P is outside B₀ and belongs to the tangent by scaling F. In codimension two there is a unique conormal up to scale annihilating B₀ and P. Its restriction to the trivial 2×2 sector is nonsingular in every such case. At least one trivial product is nonzero. Varying its second factor arbitrarily contradicts annihilation by a nonsingular form.
- **VERIFIED** No unclassified supports survive. This tests freely varying maps, with no extra constraints holding their numerical entries fixed.

## A second exclusion independent of the monad box

**VERIFIED common-wall theorem.** For any filtration by four lines admitting a common zero-slope polarization for the graded lines on the bicubic, all degrees are multiples nᵢ(a,b) of one primitive vector or all are zero. The slope is one real linear equation on the two-dimensional lattice. Since Σnᵢ=0, Σnᵢ³ is even. Also ab(a+b) is even. Thus χ is divisible by six and cannot be ±27. This holds for every charge and every recombination preserving the topological class. [Lean parity proof](Visible.lean). A stable filtration away from such a wall need not obey the premise.

**VERIFIED stronger normal test for the first balanced jumps.** The sequence of O(−3,3) gives H¹ as the kernel of the cubic matrix P from the ten dual x cubics to ten y cubics. Reverse the line to transpose the matrix. At the original witness it is invertible. More generally, allow any number of independent such kernel conditions with character twists, arbitrary moving extension vectors and both orientations. Vary P by invertible row changes on the two-dimensional trivial block and independent scalings of the other eight scalar blocks. These are deformations of the defining polynomial, not coordinate changes of the planes. All kernels transport, with transpose kernels moved contragrediently. At fixed f the restriction of H to the trivial tensor sector has matrix
$$
\begin{pmatrix}129089&-43394\\-61374&-17390\end{pmatrix},
\qquad \det=-4908121066 .
$$
Every other scalar contraction is nonzero in [normal.log](normal.log). For H to annihilate all these motions each scalar block must vanish and the nondegenerate trivial pairing forces the trivial block to vanish too. That would give P=0. At H·w=0 the radial scaling already pairs to zero, so this is a genuine shape motion. **REFUTED** Selection of the fixed-f weak hyperplane by even a stack of these independent jump conditions on any smooth free member where the functional applies. Coupled extensions with extra composition constraints are outside this proof.

**VERIFIED positive control.** [normal.py](normal.py) changes w₆ and compensates w₀ to retain H·w=0. The resulting smooth free shape has cubic rank nine and filtered normal 3(dw₄+dw₅+dw₆). On w₁₁ fixed the ten nulls are the coordinate vectors 0,1,2,3,7,8,9,10 and the differences 5−4,6−4. Direction 0 stays on the jump and moves h. This is a filtered computation. Forgetting the filtration may reduce the rank. It is not a physical SU(4) candidate.
