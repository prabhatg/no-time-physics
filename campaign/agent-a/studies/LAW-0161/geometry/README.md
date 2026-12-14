# Hidden bundles on the original bicubic

**VERIFIED scope.** Independent mathematical attack using LAW-0158 data. [Design](design.md), [wall refinement](wall.md), [chamber test](escape.md), [exact evaluator](wall.py) and [log](wall.log). The rank-three prototype with L=O(−1,1) and extension across L³ failed at the input P. That score preceded the broader wall design. No path-integral computation.

## Uniform exclusion at an abelian wall

**VERIFIED.** Pull back to the simply connected cover. Consider a hidden torus reduction of one E₈ which solves the slope equations at some interior Kähler polarization. The Picard group has rank two. Every flux component has slope zero, hence all are multiples of a single primitive line class (−a,b) with positive a,b, up to sign. For an honest E₈ torus bundle the multiplier λ is in its cocharacter lattice by primitivity. Use the usual even E₈ lattice with roots of squared length two, k=λ²/2, and the basic second Chern normalization (unit on root SU(2)). The Weyl-invariant quadratic form gives c₂=−k(−ax+by)². On a root SU(2) this is the Chern class of L⊕L⁻¹. This screen allows every central compensation or permutation on descent by testing the full cover first. It assumes the torus reduction upstairs and no nonabelian spectator curvature at the wall.

**VERIFIED.** The available nef pairings are (18,18). With x²y=xy²=3, we require both k b(2a−b)≤6 and k a(2b−a)≤6. Order the generators so a≥b. Then k b²≤6, k≤6, b≤2, a≤3. A root α contributes the line with multiplier m=⟨α,λ⟩, hence m²≤4k. The Cartan pieces have no H¹. At zero flux all cover H¹ vanish. The table gives upper lists before imposing the full root and descent conditions.

| primitive (a,b) | k | positive magnitudes m | Result for both signs |
|---|---|---|---|
| (1,1) | 1 through 6 | 1 through 4 subject to m²≤4k | all H¹ vanish at P |
| (2,1) | 1,2 | 1,2 | only m=2 in one orientation, dimension 18, constant |
| (3,1) | 1 | 1,2 | one orientation, dimensions 3 and 60, constant |

**VERIFIED.** The last row even fails a centralizer test for descent with the preserved torus background. For a root cocharacter its weight-two root space is a single line. Its equivariant line class would require 3 dividing 2(a+b) by the two projective commutators. For (3,1) it does not. In an SU(2) reduction a projective lift through the E₇ center cannot realize a nontrivial order-three commutator in a center of order two. The larger screen need not discard this row.

**REFUTED in scope.** No root with a jumping H¹ occurs at this P from such an abelian wall. At equal polarization only (1,1) is possible and there is no infinitesimal hidden bundle branch there at all. No primitive abelian choice saturates the entire gap except (1,1), k=6, by subtracting the two equalities. This local conclusion does not eliminate nonabelian walls or later obstructions involving products of constant-dimensional fields.

## Extending the rank calculation

**VERIFIED.** By the hypersurface sequence H¹ of O(−u,v) on X for u,v≥0 is the kernel of multiplication by P from ambient H²(−u−3,v−3) to H²(−u,v). The source is dual degree u in the first plane times degree v−3 on the second. The target uses degrees u−3 and v. Negative polynomial degrees give zero. Multiplication deletes three indices on the first side and adds three on the other. For u=v the evaluator blocks the square matrix by phase and checks all determinants modulo 10009 and 10039 through v=9. Each nonzero determinant lifts. Swapping the two planes transposes the square map. Only v=3,4 are needed for the exhaustive wall test.

**VERIFIED.** Injectivity at (v,v) implies it at (u,v) for every u≥v. For a nonzero kernel vector some sequence of u−v single-index contractions produces a nonzero vector with first degree v. The contractions commute with P. Thus at the witness H¹ vanishes on the entire half-strip u≥v, 0≤v≤9. With v<3 the source vanishes automatically. The same holds with planes exchanged. The bound nine is a computational extension, with no claim for higher balanced degrees at this P.

**VERIFIED for very general invariant shape.** At each balanced degree specialize P to (∑xᵢyᵢ)³. In factorial-normalized dual coordinates the multiplication operator is the cube of ∑yᵢ∂/∂Xᵢ, the lowering operator in the simultaneous sl₂ action on (Xᵢ,yᵢ) pairs. On homogeneous polynomials of total degree 2v−3 its cube takes weight 3 isomorphically to weight −3 by the irreducible strings. This specialization is invariant. Its singular hypersurface is used only to test a polynomial determinant. Each exceptional determinant cuts a proper closed set in the invariant parameter space. Outside their countable union the half-strip vanishing holds in all degrees. For line classes of nonpositive equal-polarization slope the remaining all-nonpositive case has no H¹ by the same sequence.

**VERIFIED consequence.** For such very general shapes no bundle of rank greater than one filtered by lines can be stable upstairs at equal polarization. Whenever two adjacent factors occur in ascending slope order, the extension of the higher by the lower splits by H¹ vanishing. Swap the two factors in that subquotient, pull back the new filtration, and repeat. A descending filtration has first slope at least the average. Equal slopes give a split sum. At the witness the same argument applies if every mixed difference tested has smaller absolute bidegree at most nine. Stability downstairs need not imply stability upstairs.

## A nonambient extension in a different chamber

**VERIFIED.** Use L=O(−1,2) and 0→L→E→L⁻¹→0. The projective commutator vanishes, so choose a linearization and its inverse. H¹(L²) has dimension 18 by the kernel above, with target zero. H⁰,H²,H³ vanish. The free action implies two copies of the regular representation by holomorphic Lefschetz. Choose any nonzero invariant class. Averaging the extension cocycle gives an equivariant nonsplit extension. Ambient H¹ of O(−2,4) is zero. This extension as a filtered bundle cannot restrict from the corresponding ambient extension. Another ambient presentation is not excluded.

**VERIFIED stability.** At J=x+3y the slope of O(a,b) is 45a+21b. Thus L has slope −3. A saturated destabilizing line would extend from its reflexive hull and either lie in L or map into L⁻¹. The latter gives L⁻¹(−D) for an effective D. The case D=0 splits the extension. Any nonzero effective divisor has nonnegative bidegrees by the hypersurface sequence, hence D·J²≥21. Neither case destabilizes E. This chamber matters since L has positive slope at J=x+y.

**VERIFIED visible stability at the same point.** Use the inherited [LAW-0158 equal-polarization and smoothness tests](https://github.com/prabhatg/no-time-physics/blob/6020e5c4a122720a799f16750d3e3af18dc14afc/campaign/agent-a/studies/LAW-0158/selection.md). A rank r destabilizing determinant O(a,b) maps to ∧ʳV⊂∧ʳB, so a,b≤r, 15a+7b≥0. Only a+b<0 is new. This forces a positive, b negative and −b≤⌊15a/7⌋. For r=1,2 test the largest −b at each a. Any smaller −b injects by multiplication by a nonzero y polynomial. The induced map ∧ʳB→∧ʳ⁻¹B⊗C contracts one leg against f. Its kernel is ∧ʳV. For the monomials contributing from the source, the output first degree is at most two, so there are no hypersurface reductions. Both primes give full column ranks 18,144,45 for (r,a)=(1,1),(2,1),(2,2).

**VERIFIED rank-three case.** Use ∧³V=V*. Twist the dual monad by (−a,−b). The B* twist has no sections. For the second target dual summand H¹(−a−2,−b−2) vanishes unless −b≥5, in which case a=3, −b≤6 and the half-strip proof gives vanishing too. For the first target dual summand the map into the three x-source duals on H¹ is induced by multiplication by the y coordinates, since the first visible row coefficient is one. Under the injection into ambient H² the x degree stays fixed, and multiplication on the ordinary y polynomial factor is injective. Thus H⁰ of the twisted V* vanishes in every new case.

**VERIFIED ordinary budget.** The hidden c₂ pair is (9,0), leaving (9,18). Downstairs an effective representative of the remainder is the pushforward of one x-axis and two y-axis lines. Pullback sums nine translates. Equality follows by the two divisor pairings upstairs and the [torsion-free degree-four argument](https://github.com/prabhatg/no-time-physics/blob/70fc6b64479668b7be3f6cf1c16a956dbc9326a2/campaign/agent-a/studies/LAW-0159/physics/hidden-review.md). This is an effective remainder only. **UNRESOLVED** A consistent additional sector or five-brane realization, its dynamics and an IR measure.

**VERIFIED instanton discriminator.** On a rational curve of bidegree (dₓ,dᵧ), the subline has degree ℓ=2dᵧ−dₓ. If ℓ>0 the spin-twisted restriction has sections, so the hidden determinant vanishes. In particular the candidate kills every (1,1) graph even before the sum. At ℓ=0 the extension splits on the sphere because H¹(O)=0 and the hidden factor is nonzero. The first mixed degree surviving this zero-mode test is (2,1), if such curves contribute. For ℓ<0 the pulled-back extension class matters. **UNRESOLVED** A nonzero class sum, Ward evasion, or any selection of Δ and h. At fixed geometry the visible f is still free.

**VERIFIED replay.** Run in this directory with LAW-0160 requirements.

```bash
sha256sum -c design.sha256 wall.sha256 escape.sha256
python wall.py | diff -u wall.log -
```
