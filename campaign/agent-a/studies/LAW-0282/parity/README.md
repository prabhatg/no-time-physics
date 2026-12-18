# An exact sign test and its failure on the full triangulation

Independent adversarial audit. The supplied information was the rooted forward rule, its claimed selection rule and the backward and Freudenthal alternatives. We used the same bilinear, Haar links and curvature convention as the [cell calculation](../cell/README.md). No time evolution, metric length or fermion saddle is assumed.

[Plan](design.md) · [Follow-up](extra.md) · [Search](search.py) · [Checks](audit.py) · [Results](audit.log) · [Lean](Parity.lean)

## Adding the reverse corner still forbids propagation

For the doubled model draw a bipartite graph with vertices Pᵢ (forward root) and Nᵢ (backward root). Each independent axial link joins Pᵢ to Nᵢ₊ₐ. Flipping its central sign changes the bilinear on that link at either endpoint. The same sign multiplies any spin triangle containing it. Keep all chord signs fixed. Every volume or curvature vertex acquires exactly the product of the signs on the four axial rays at its root. This remains true even when a chord is shared between two triangles. Thus flipping the axial signs along any cycle preserves the action and Haar measure, including in the forward-only submodel.

Translate the first insertion to P₀ and permute its two axes to 1 and 2. Choose a in {1,2}, c in {3,4}, and a third distinct d, using direction letters also for their unit vectors. Flip the six physical links along

    P₀ → Nₐ → Pₐ₋d → Nₐ₋d₊c → P꜀₋d → N꜀ → P₀.

The first probe Q₀,₁₂=f₀₁·f₀₂ changes sign, since precisely one of its two legs flipped. Among eight such loops the only node common to all is P₀. Thus one loop avoids any second signed node, even the backward one at the same physical site. Reversal interchanges P and N. All loop coordinates lie between −1 and 1, so their equality pattern holds on any N≥4 torus. The [audit](audit.py) enumerates them, checks one and two sign changes, and uses Z3 on the intersection. [Lean](Parity.lean) verifies sign and normalization implications.

This proves exact vanishing of the one-point and distinct-node two-point off-diagonal insertions to every order wherever Z≠0. A repeated identical insertion on the same node can survive. The selection rule does not eliminate diagonal strain or other composite probes. The graph incidence uses no synchronized clock.

## Why full simplices differ

The volume term V at one root has odd link support equal to its four-ray star. A curvature term R at the same root has the star plus a chord, since the two triangle edges and two remaining bilinears supply precisely those four rays. If both V and R are present, preserving the sign of each forces every chord sign to be +1. Every simplex edge can occur as a chord for some root. Even in V alone two different stars rooted at the origin can differ by exactly the two legs of Q₀,₁₂. Each uses a different one of the two axis intermediates on a chain reaching (1,1,0,0). These stars show that no common action-preserving link-sign assignment can flip this Q while preserving each interaction term. The corresponding VV insertion nevertheless fails Grassmann saturation because the root would require ten generators.

We searched the infinite Freudenthal cover with a positive monomer mass m and one Grassmann pair of four-component spinors per site. The results also apply for N≥7. Link parity requires that the symmetric difference of all interaction supports equal the probe support. Require even fermion degree ≤8 at every site, counting only the f legs of R and all V or Q legs. Each surviving site then has the degree capacity for scalar mass insertions. This test alone cannot certify nonzero amplitude.

For Q₀,₁₂ paired with the same probe displaced by e₁ or e₃ the four source links are distinct. One V would require a common root, and one R has odd support size. For two terms of equal size, both must hit the target; a mixed VR has odd parity. For three terms choose any first term hitting the target. The residual has more than one link in all cases. Each remaining term must touch the residual since two supports have sizes differing by at most one. Every term touching any specified link lies in an incident simplex. This makes the search exhaustive. Link supports uniquely identify root and chord. A repeated term cancelling an identical term in parity could only leave an impossible one-term target. All vertices needed lie in the coordinate box [−2,4]⁴, injective for N≥7.

**No paired candidate survives through three insertions** at these two displacements. This covers every mixture of V and R there. It does not cover arbitrary source separation or higher orders.

## First connected channels with individually tagged curvature terms

For a *single* Q₀,₁₂ exactly 18 unordered pairs survive at second order. They have the same rooted triangle with tips j,k, and f legs to s and a, or s and b respectively, with a=e₁ and b=e₂. The two neighboring oriented simplices give opposite signs in the common order (root,j,k,s,a) versus (root,j,k,s,b). Independent triangle links make the holonomy Haar. For H_cd=ε_abcd F_ab, the [cell trace](../cell/cell.py) gives E H_cd²=2 for distinct c,d. Thus the summed variance is 24.

At unit mass, the normalized generating determinant for the three f spokes is (1+|t₁|²+|t₂|²+|t₃|²)⁴, by eliminating the three leaves and using the Clifford identity. Two derivatives on each spoke give 192 times the three index-pair deltas. Combining orientation, variance and the two factors 1/30 gives −192·24/900=−128/25 per pair. At common coupling the coefficient of κ² in ⟨Q₀,₁₂⟩ is **−2304/(25 m⁶)**. This orientation-dependent mean must be subtracted in a connected test.

Now independently label each rooted curvature coupling. The [witness log](audit.log) gives two pair specifications (root, triangle tips, common f leaf) in each geometry. Reconstruct that pair's remaining f legs by adding e₁ and e₂ respectively to its root. Each tagged example has disjoint link sets and one shared fermion site. Checking the 62 proper nonempty subsets of the six insertions shows that only the two three-insertion groups obey link parity. Hence the only disconnected subtraction is their product.

The f graph in each example is a tree with a repeated pair on every spoke. All triangle holonomies integrate separately. The normalized Gaussian determinant on a tree of spinor links with vector sources tₑ is the fourth power of its matching polynomial in |tₑ|². Eliminate leaves successively. Each diagonal block stays scalar because the product of the two opposite source blocks is −|tₑ|² I; at each step the Schur complement adds |tₑ|² divided by the current leaf diagonal. The same recurrence for one scalar copy is the weighted matching expansion. To extract one power of every |tₑ|² in four copies, color the tree edges by their chosen copy with different colors at every incident vertex. A vertex of degree j has (4)ⱼ=4!/(4−j)! color assignments before matching the parent-edge color. Gluing the two trees at degrees j and 1 therefore scales the disconnected amplitude by r=(4)ⱼ₊₁/[(4)ⱼ (4)₁]. This argument uses the whole spinor determinant, including the shared mass complement.

| Separation | Gluing | r | Connected coefficient per designated four-tag product, in units m⁻¹² |
|---|---|---:|---:|
| e₁ | Root to leaf | 1/4 | −12288/625 |
| e₃ | Leaf to leaf | 3/4 | −4096/625 |

These are nonzero coefficients for independently addressed interactions. **The sum over all fourth-order terms at equal couplings remains unknown.** Nonzero local amplitudes cannot establish a collective spin-two particle, a positive pole or any correlation length. The arithmetic uses analytic Clifford and Haar inputs, exhaustive finite incidences, exact rational moments, four Lean statements and three Z3 checks (one UNSAT and two SAT). Run `bash replay.sh` in the parent environment.
