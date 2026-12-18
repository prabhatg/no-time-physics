# A signed contribution in the saturated mixed theory

[Forecast](design.md) · [Power.lean](Power.lean) · [Dependencies](Power.log) · [Checks](crossed.py) · [Tagged packing](packing.txt) · [Log](crossed.log)

The full mixed action has a finite-volume strong expansion with a generically nonzero leading coefficient. A negative term survives even **at the leading power** on a periodic four-dimensional box. It involves crossed triangles. The positive graph representation derived for the pure volume limit cannot be carried across simply by assigning independent positive weights to repeated curvature vertices. This leaves open the sign of the total mixed sum or an alternative positive regrouping.

## Accounting without a saddle

Write n for the number of old vertices, 3n for the number of centers. Take the [parent simplex conventions](../../LAW-0281/simplex/README.md) with unit scalar monomers, L=t⁴, K=k t² and fixed real k. Use periodic quotients preserving site types and keep parallel links distinct. Each old site has eight Grassmann generators. A central volume or curvature uses exactly 4 or 2 old generators, equal to its power of t. An old-rooted volume uses 7. An old-rooted curvature uses 3 when an active f ray ends at the center and 4 otherwise. With x,y,z those three old-rooted populations and h old monomer pairs, the total exponent is

    8n − 3x − y − 2z − 2h.

Thus the top coefficient requires only central vertices and complete old-site coverage. Equivalently rescale each old spinor and bar by 1/t. The Jacobian gives t^(8n) and the top integral has no old mass. Simultaneously negating all links kills odd total curvature number. A Clifford reflection at every vertex conjugates links by a Haar-preserving automorphism and changes sign of both epsilon vertices. Bars and spinors have canceling Jacobians. Hence total volume count is even too.

For a given center C let V_C and R_C be the sums over all facets and all applicable chord choices rooted there, with their orientation signs and [parent normalization](../../LAW-0282/cell/README.md). Each term is odd on exactly one radial link from each opposite pair. Central vertices at other centers do not use these radial links. At leading power the local number of terms must therefore be even. At most eight center generators are available. The resulting exact leading coefficient is the old massless integral of the product over C of

    ∫ dU_radial,C dGaussian_C [1 + V_C²/2 + k V_C R_C + k² R_C²/2 + k⁴ R_C⁴/24].

Integrate each old-to-old link **once** outside the product. In the quadratic terms the two facets must agree. An initial argument missed the mixed V_C R_C state. Lean failed the proposed four-state proof and the explicit Z3 control confirms local parity allows this fifth state. The corrected degree argument uses global reflection. If v,r are total vertex counts, 4v+2r=8n with both even forces 4 to divide r. Consequently

    t^(−8n) Z(t,k) = P_n(k⁴) + O(t⁻⁴),   degree P_n ≤ n.

The pure-volume remainder is O(t⁻⁸). The [Gaussian Gram bounds](../../LAW-0282/bound/README.md) give, for t≥1, a coarse absolute error at most t⁻⁴ exp[48n(4096+3072|k|)] by summing all coefficients in absolute majorant at t=1. This is strictly a finite-volume estimate.

At k=0, only V² on identical facets survives at each active center. A chosen facet consumes one pair at each of its four old sites. Each such star has weight 1/75 times the [nonnegative chiral source coefficient](../../LAW-0282/gas/README.md). Take all integer centers and all four positive axial rays. Every old vertex has degree four and so does every active center. Assign the first two directions to one chiral lift, the last two to the other. Each lift is a cycle cover and its coefficient is positive. This gives P_n(0)≥75^(−n), including periods that retain distinct parallel bonds and four distinct endpoints per facet. Thus there are at most n exceptional real values of k⁴ for which the top vanishes. For |k|≤1, |P_n(k⁴)−P_n(0)|≤|k|⁴ exp[48n(4096+3072)] gives a very conservative sufficient positivity window. Neither estimate is uniform in n.

## Signed witness at the highest possible curvature degree

Give each **rooted** triangle term an independent tag before expanding the exponential. On the side-four torus, n=128, take central sites C=0 and D=(1,1,1,1)/2 with common facet a,b,c,d the four positive unit vectors in that order. At each use the two distinct terms with chords ab and ac. Their f rays are respectively cd and bd. The relative orientation is negative at each center, so the product of the two relative signs is positive. The remaining 254 centers listed in [packing.txt](packing.txt) each supply two identical curvature terms. Every line gives center, two chord endpoints, then two f endpoints in doubled coordinates modulo eight. A binary incidence search used one variable per center and unordered ray pair, capacity one per center and the deficits below. Chords were assigned greedily among the complementary rays. The stored witness needs no optimizer to replay.

* All these spectator chords are private and avoid ab and ac. Three spectators link b and c and none of the others meet them with f. Each old site receives four pairs in total. At d, two of those pairs come from C,D. The [verifier](crossed.py) checks every facet and incidence.
* Each spectator contributes 4/75 times the coefficient of one squared source radius per f ray by conditional Haar integration of its private chord. In the chiral graph each such ray belongs to one of two lifts. The determinant of a chiral block is det(I+AA†), with A a matrix of quaternion hopping blocks between old and center sites. Use the [parent path and cycle rule](../../LAW-0282/gas/README.md) on the unconstrained part of this graph.

### Reduction of the crossed centers

The d link at each crossed center occurs only in the two f factors. Its vector source direction can be absorbed into its independent Haar blocks. Thus differentiating with indices j,l gives twice δ_jl times the coefficient of the squared radius. The remaining b,c sources are linear. Denote the chord matrices by V_ab,V_ac and short transports from old sites to C by U_i. Set P=U_a V_ab U_b† and Q=U_a V_ac U_c†. These are independent Haar conditional on U_a and the chords. For H_ij(P)=ε_abij F_ab(P), define M_ij=E[H_ij(P)P]. The contraction of the two marked transport blocks, one adjointed, is controlled by

    Σ_ijk M_ij γ_k γ_i M_kj† = −3 I.

The [matrix check](crossed.py) uses the signed quaternion axes for first and second moments, with exact dyadic arithmetic. Indeed the product of the hopping blocks is U_b† γ_k γ_i U_c. Substitute U_b†=V_ab† U_a† P and U_c=Q† U_a V_ac. The average is −3 V_ab† V_ac. To see why this suffices also for individual entries, first remove the fixed right factors V_ab,V_ac. The two blocks are real quaternions in each chirality. The joint second moment is invariant under common left Spin(4) by frame rotation at the center and common right Spin(4) by integrating U_a. Mixed chiralities vanish. Each 2-by-2 quaternion block has a unique invariant bilinear under left and right SU(2), the Euclidean dot product of its four real components. Thus the marked pair acts as −3 times two **identical** Haar blocks with the respective chord factors restored. The same argument covers two unadjointed entries.

Both centers use the same chord factors. They can be gauged away at b,c since the ordinary spokes retain independent Haar laws. The two common left factors can be removed at C,D because the d links are independent. We obtain a coherent square with unit blocks, times 1/150 per crossed center from 2·3/30² including the relative sign. Both marked links at each center have the same chiral lift. They must use the same lift at the other center too, since each old site in a given lift needs an even number of insertions and ordinary radial rays each provide two. This gives a factor two for the common lift choice.

### Sign of the coherent square

Call this lift active. Its two rows b,c receive the three ordinary spectators as a diagonal pair M_b,M_c and an off-diagonal quaternion Y in the Schur matrix on old vertices. M_b,M_c are sums of squared radii assigned to the active lift, with zero old bare masses. Each spectator assigned to that lift on both ends contributes the product of its radii times an independent Haar quaternion to Y. Inactive endpoints contribute to the other lift.

To count the two d rays, give d a formal mass μ in each lift separately. Write s,t for their radii in the active lift, setting either to zero if it is instead in the other lift. Eliminating d gives the two-center inverse L=(I+vv†/μ)⁻¹ with v=(s,tU)ᵀ and U Haar. Set Δ=1+(s²+t²)/μ. Write u,w for the two real source vectors on b,c indexed by C,D. The two-dimensional quaternion Schur determinant for b,c, including the factor from d, becomes

    μ² Δ² [(M_b+uᵀLu)(M_c+wᵀLw) − |Y+uᵀLw|²]².

Extract u₁u₂w₁w₂. If L has diagonal l,m and off-diagonal q, the determinant inside the square has quartic part (u₁w₂−u₂w₁)²/Δ. The squared quadratic part contributes 8M_bM_c Re(q)² + 8 Re(Y)² lm + 8(Y·q)(Y·q†). Average the independent isotropic directions of q and Y, using lm=1/Δ+|q|². The coefficient including the prefactor is

    μ² Δ (−4M_b M_c + 6|Y|²) + s²t² (2 M_b M_c + |Y|²).

The other lift contributes its unmarked d factor μ²Δ² using its own mass and radii. An independent mixed-derivative interpolation of the squared determinant on the signed coordinate nodes ±1,±2 tests five cases. The displayed identity uses only even second moments after extraction, so positive quaternion axes suffice in this interpolation.

Exactly one of the three spectators must use the active lift at b and one at c. For a term A M_b M_c+B|Y|², choosing the same spectator gives A+B and leaves a cycle of weight 3 in the other lift. Distinct choices give A and leave a path of weight 2. The sum is 9(A+B)+12A. This is −30 for the first bracket and +51 for the second.

Let a_j be the weight of the remaining spectator graph with j of its two d rays in the active lift. All other old vertices in that graph are saturated. By chiral swap a₀=a₂ and all weights are nonnegative. To join the two parts at d, the powers of the formal mass in the special calculation must be j and 2−j. Divide by binomial(2,j)². Indeed each sector conserves the number of bars minus spinors separately after the center integrals, so at the only common site its open indices occupy matching exterior degrees. Haar invariance makes the remaining tensor scalar on each exterior power of the SU(2) doublet. Gluing two complementary degree counts therefore divides by the number of choices of occupied colors in each lift. The signs are fixed by monomer complementation. For mass insertions alone this rule gives the ordinary binomial product.

For j=0 both d links of C,D are active, giving +51. For j=1 there are two assignments, a factor 2 from the other lift and a divisor 4, giving −30. For j=2 both are inactive, giving −60. The exact tagged coefficient, with k and t stripped off, is

    2 (4/75)²⁵⁴ (1/150)² [−9 a₀ − 30 a₁] < 0.

In fact a₁>0. Suppress each remaining degree-two spectator to make an edge on old sites. Each old degree is even. Orient Euler cycles and assign the outgoing half of each edge to the active lift and the incoming half to its complement. This realizes two rays of each color at every old site except d where it realizes one each. The code verifies this witness. As a check with distinct private d leaves, unit monomers and no spectator stars, the two-center coefficient is −2/625. A background phase only on f at C–b reverses the tagged term under a shift by π because that f occurs just once. The neutral triangles do not change. This parity test for one tag does not determine the first harmonic of the untagged sum.

**Scope.** The capacity and sign implications have six Lean statements. Z3 checks three exclusions and two allowed cases. The Haar, Schur, degree-gluing and graph reductions are analytical. The periodic incidence certificate and finite matrix checks are exact computations. The negative coefficient concerns a specified rooted monomial at power k⁵¹² t¹⁰²⁴. It gives neither a negative total partition function nor a measured probability. Run bash replay.sh in the parent environment, optionally with --skip-lean.
