# Gate and follow-up to Agent B

## What applies to this bicubic?

**VERIFIED.** The cover is a favourable hypersurface by weak Lefschetz. Both divisor directions descend rationally. Its 11 invariant shape coordinates come from taking the 12 invariant bicubics up to scale. The visible monad has three rank defects in the ambient product and none on X. Its worldsheet quadratic gauge anomaly by itself is nonzero. Thus the visible data alone do not constitute an anomaly-free model to which one can apply a cancellation theorem. Non-favourability is absent. The visible target charges do not produce a noncompact bosonic branch in the usual positive chamber test.

**REFUTED as a logical inference.** Favourability alone does not establish cancellation. [Beasley and Witten](https://arxiv.org/abs/hep-th/0304115), [Bertolini and Plesser](https://arxiv.org/abs/1410.4541), the [CICY examples](https://arxiv.org/abs/1707.07214) and the [later study of monads and compactness](https://arxiv.org/abs/1912.07222) have hypotheses and examples. They do not establish a necessary and sufficient test for arbitrary hidden completions, quotients and measures. Conversely a defect outside X does not prove evasion.

**VERIFIED within a charged-field model.** With the [explicit hidden monad](mixed.md) the gauge anomaly cancels and the couplings-off bosonic zero modes pass the pointed cone compactness test for all nonnegative bidegrees of positive sum in a generic adjacent chamber. The left term is charged, so using the neutral-Σ argument verbatim would be an error. [Charge table and Z3](glsm.py) and [derivation](physics/hidden-review.md).

**CONDITIONAL.** If holomorphy through that limit and the usual correlator and measure argument extend to this charged model, the surplus of six units cannot be removed by any collection of holomorphic vertices. The resulting vanishing instanton superpotential gives W=0 and all 21 partial derivatives zero identically, selecting neither normal. The rival meromorphic graph prescription gives a different mixed shear derivative. **UNRESOLVED** Physical cancellation in this completion. The visible determinant by itself cannot decide. No uncontrolled phase for each orbit has been fitted.

## Geometry and the meaning of the Pfaffian

**REFUTED literally.** Untwisted V restricted to a sphere cannot be four copies of O(−1) because its degree is zero. For the visible factor write the splitting as a sum of O(kᵢ) with ∑kᵢ=0. Absence of sections after twisting by O(−1) means all kᵢ≤0, hence all zero. Equivalently the **twisted** restriction is O(−1)⁴. Throughout, the computed Pfaffian representative is the holomorphic determinant for the complex visible block. Zero modes of other sectors remain relevant.

**REFUTED for every degree through the proposed points.** P(eᵢ,eᵢ)=−1288180 for all three indices by [direct substitution](symmetry.log). They are outside X. Even changing P to put one there would introduce a fixed point of the phase generator and spoil the free quotient. The mechanism producing the algebraic evaluation functional for the quartic tensor therefore supplies no such instanton family. All axis Pfaffians are nonzero at the joint locus. Other mixed zero sets away from these points remain open.

**VERIFIED cross-check.** [mirror.py](mirror.py) uses the toric [mirror theorem](https://arxiv.org/abs/alg-geom/9701016). For bidegree (a,b) expand
$$
\frac{\prod_{j=1}^{3(a+b)}(3X+3Y+j)}{\prod_{j=1}^a(X+j)^3\prod_{j=1}^b(Y+j)^3}
$$
through second order in the two hyperplane classes. Keep the four Novikov coefficients 00,10,01,11. Divide by the scalar period and remove the exponential of the linear terms. Pair the quadratic terms with X or Y using ∫X²Y=∫XY²=3 and convert to flat coordinates. [Divisor coefficients](mirror.log) give 189, 189 and 8262 for the corresponding primitive genus-zero invariants upstairs. There are no degree-divisor cover corrections. The two rulings have 21 actual orbits each. The mixed virtual number divided by nine is 918. Only a simple mixed witness and the full boundary computation have been obtained, with no enumeration claim for the 918.

## Dependence on the jointly moving 21 parameters

**VERIFIED in a declared local frame.** At each moving line divide the Pfaffian by its nonzero value for the **fixed reference map on that moving line**. This removes the orbit-dependent choice of fiber frame. The seven coefficient functions in [lines.md](lines.md) span the bundle dependence per ruling. Passage to the local ten-coordinate slice does not reduce this span. Restoring the presentation parameters changes the entire ruling by a common factor, since the two row and source scalings act by characters and the common shear has no effect. The rank seven at the witness thus gives rank seven over germs of meromorphic shape functions as well.

**VERIFIED.** At each prime [variations.py](variations.py) solves the differentiated incidence equation J δx = −δP on the entire finite line algebra. The radial equation variation has zero tangent. Differentiate the seven normalized sections using the quotient rule. Store the seven values and 12 blocks of seven derivative vectors in [jets.csv](jets.csv) as coefficients of 1 through Z¹⁸⁸, after ruling, prime and zero-based row. Evaluation at the 189 distinct roots is an invertible change of coordinates. The rows are invariant, so the upper bound is 21. The successive ranks are 7, 13, 19, 21 at both primes in each ruling. The minors lift by étaleness. A constant relation among the 21 locally labeled functions for all shapes and maps would annihilate all these rows, which is impossible. The two blocks separate by their independent quadratic dependence on the map before slicing. **CONDITIONAL** This test is sensitive to shape-dependent, orbit-dependent reweighting. A shape-dependent relation at each P, including the residue sum, is fully compatible with this result.

## Geometric fixed loci before cohomology

**VERIFIED in the specified family.** Use the [normalizer and chain-lift argument of LAW-0158](https://github.com/prabhatg/no-time-physics/blob/6020e5c4a122720a799f16750d3e3af18dc14afc/campaign/agent-a/studies/LAW-0158/symmetry.md), now varying both P and the map. Restrict to this equivariant presentation and to Wilson actions fixing the color character t and fixing or reversing the weak character h_W. This includes the right-handed Weyl exchange. In the 432 cosets there are 48 induced actions on the character plane and nine relative Weyl translations. In the matched lift the invariant bilinear pairs the two factors. A relative translation has commutator character χ on the first target and 2χ on the second. Equivariance even up to a common character requires χ=2χ. A triangular change cannot change the diagonal characters. This excludes 384 twists. For each of 12 embeddings t=10 or 20 with h_W independent, 42 further actions change t and four change the weak pair. [All 5,184 tests](fixed.csv) leave the identity and a reflection.

**VERIFIED.** For t=10 and h_W=01 the reflection exchanges x,y. Conjugate by matched opposite quadratic phases on the factors to shift h_W by a multiple of t, and allow sign choices for the two generators. This covers the other cases and preserves the diagonal coordinate points. The ± eigenspaces on P have dimensions 8 and 4. Odd P contains the fixed diagonal and fails freeness of the deck group. Even P meets the diagonal in a sextic or contains it, so the exchange is not free. It preserves the residue volume form because the factors have even complex dimension. There is no surviving new free action or geometric R symmetry in this scan.

**VERIFIED.** Normalize a=b=1. Exchange sends the six lower coefficients of one block to those of the other in order 1,2,3,6,5,4 by the [monad formula](bench.py). The raw even and odd spaces have dimension six each. Quotient by the common even shear and overall scale. An odd class has an odd representative since the shear can be removed by averaging. Only the even fixed class forces Δ=0. The original witness is outside both. **UNRESOLVED** Whether a smooth stable member of this new fixed family has the requested spectrum. No new cohomology computation was used to promote it.

**CONDITIONAL light-field screen.** Assume precisely three families and one light pair, a lift preserving SU(4), and no additional charged light states. The even exchange swaps the two source triples and fixes the targets, giving determinant −1 on V. Restore determinant one with ρ⁴=−1. The natural exchange signs on Q,L are positive in the assumed polynomial matter presentation. Indeed the trace on the fixed characters of the two targets counts one and two diagonal shift orbits of monomials respectively. Exchanging source triples has trace zero. Trace three at dimension three forces all signs positive. The right-handed gauge Weyl matrix squares to −1 on doublets. Each exchanged u,d or e,N pair has phase product −ρ² and the exchanged Higgs pair has product −ρ⁴=1. Its antisymmetric weak contraction changes sign, forbidding a mass for an assumed single pair. This permits rank-three related Yukawas, for instance identity with exchange phases absorbed, and massive triplets with opposite natural signs. Exact exchange would tie up and down spectra in invariant kinetic metrics. This test cannot guarantee even one pair exists or that the original local Higgs equation extends here.

**REFUTED under equal levels and a single universal shift.** The SU(3) instanton phase from the six Q factors and the three u,d exchange determinants is ρ⁶(ρ²)³=−1. SU(2) has ρ¹² from Q,L and −1 from the Higgs determinant, giving +1. [Enumeration of all four lifts](symmetry.log) confirms the mismatch. Neither strict cancellation nor a universal Green–Schwarz shift works with these assumptions. Additional axions with different couplings or other representations would change the question.

## An effective R symmetry and its cost

**VERIFIED charge test.** For cyclic order n, θ of charge 1, odd complete-family charge q, let the two Higgs charges be H=2−2q and give a second heavy vector charge 2−H. Off-diagonal heavy masses and full Yukawas are allowed. Require the direct masses and all three undressed quartics forbidden. Assign h charge 2−2H and Δ charge 2−4q assuming the corresponding leading couplings are linear with nonvanishing invariant multipliers. A new vacuum must also eliminate the surviving QQQL term. The doubled mixed anomalies are
$$
A_3=12(q-1)+6,\qquad A_2=12(q-1)+4+2(H-1).
$$
**VERIFIED.** Equal residues reduce to 4q=0 modulo n. [Direct scan](charges.csv) and [exhaustive Z3 blocking](symmetry.py) give the following necessary survivors for even n from 4 through 24.

| n | q |
|---|---|
| 4 | 1,3 |
| 6 | 3 |
| 10 | 5 |
| 12 | 3,9 |
| 14 | 7 |
| 18 | 9 |
| 20 | 5,15 |
| 22 | 11 |

**VERIFIED.** Only (6,3) has both strict non-Abelian residues zero in this table. In general, for odd q and even n the divisibility condition requires n=2m with m odd and q=m, or n=4m with m odd and q=m or 3m. Exclude n=2. **UNRESOLVED** A genuine discrete gauge symmetry. Abelian levels and flux lattice, gravitational and hidden anomalies, axion transformations and masses are missing. The partial gravitational column is −21+13+48(q−1)+4(H−1), omitting hidden and neutral fields. No scan of other threefolds is implied.

**VERIFIED stronger obstruction without a degree cutoff.** For any n>2 with this universal shift the target charges are Δ=2 and h=−2 modulo n. A fixed point forces both coordinates to vanish, but a term linear in Δ is always permitted. Moreover neither Δ² nor Δh has charge 2. With just the two normals the Hessian has a zero row there. The R symmetry alone therefore guarantees neither stationarity nor a nonsingular mass matrix. This conclusion uses the Taylor coefficients at the fixed point, so including arbitrary higher powers of these two variables cannot repair it. [Z3 and algebra](rtest.log) · [Lean](Gate.lean).

**CONDITIONAL constructive alternative.** Introduce singlets U,V of charges 0,4 respectively. In local dimensionless coordinates let
$$
W=\Delta(U+C)+h(V+B\,\mathbf 1_{n=4})+h^2\mathbf 1_{n=6}.
$$
Then W=∂W=0 exactly at Δ=h=0, U=−C and V=−B for n=4 or V=0 otherwise, in this four-field sector. Its Hessian has determinant one. For small symmetry-preserving analytic perturbations the implicit function theorem gives a unique nearby critical point, which stays fixed under the group and hence retains W=0. This motivates looking for neutral and charge-four partners and a nonsingular pairing. It is an effective example with independently supplied couplings, not a solution on the 21 geometric moduli. **UNRESOLVED** A compactification producing those couplings while satisfying the rest of the constraints.

## Explicit quotient labels

**VERIFIED.** For each ruling let u be the covector of the line and y the point in the other plane. In the chart u=(−a,−b,1), y=(1,c,d), divide the evaluated Pfaffian by ∑uᵢyᵢ⁵. The denominator is invariant in homogeneous coordinates, has the same bidegree, and is a unit on the scheme. [orbits.py](orbits.py) acts on both coordinate triples by all nine simultaneous cyclic shifts and phases, renormalizes each, and checks the defining polynomial, chart coordinates, label and pointwise distinctness. [The four monic degree-21 eliminants](orbits.log) in increasing order enumerate the quotient over the respective finite fields. Each root labels exactly nine lines by taking its preimage in [lines.json](lines.json). Separability and separation lift, with actual coefficients in characteristic zero defined by the same incidence and label formulas. These labels distinguish individual orbit values at the witness without providing physical weights.
