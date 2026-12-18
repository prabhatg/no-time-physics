# A shared center selects one chirality for both chords

[Initial test](design.md) · [Angular calculation](angular.py) · [Angular log](angular.log) · [Follow-up](extra.md) · [Two-center calculation](pairs.py) · [Two-center log](pairs.log)

**Independent local review.** The proposed four-curvature placement and the [curvature convention](../../LAW-0282/cell/README.md) and [single-chord reduction](../../LAW-0284/chord/README.md) were shared. The evaluators here were written separately from the global sum. This result concerns the unmarked leading strong-coupling integral at zero applied phase. The powers of k are stripped off.

## Two different triangles on one facet

Order the four distinct rays A,B,C,D. The center carries one curvature on chord AB and one on CD. The order change AB CD to CD AB is even. The facet orientations thus multiply to +1. Both rooted terms are distinct, so the exponential gives 1/30² with no residual factorial. Write U for an old-to-center transport and V for the corresponding chord transport, with triangle U_A V_AB U_B†. Each of the four f factors now occurs once.

With Euclidean Hermitian Clifford matrices, define

    B_cd = −(1/2) Σ_ij ε_ijcd γ_i γ_j,      H_cd(P) = tr(B_cd P).

For each ray with unit source direction s absorb γ(s) into the hopping block A_s=γ(s) U_s. Conditional on the direction its two chiral blocks are independent unit Haar quaternions. The determinant in the rotated blocks no longer depends on the direction. Set M=A_A V_AB A_B† and N=A_C V_CD A_D†. Both are block diagonal. Recovering the linear derivative in direction a means integrating 4s_a against the single source factor. The same s enters the corresponding triangle exactly once through U_s=γ(s)A_s. The rule 4 E[s_a s_i]=δ_ai leaves a single γ_a. The contraction before the factor 1/30² is therefore

    Σ_abcd tr(B_cd γ_a M γ_b) tr(B_ab γ_c N γ_d)
      = 48 Σ_{ℓ=±} tr(M_ℓ) tr(N_ℓ).

To check the equality on all real quaternion blocks, expand each input in the four axes I,iσ₁,iσ₂,iσ₃ on each chiral block separately. The full eight-by-eight bilinear matrix is diag(192,0,0,0,192,0,0,0). A scalar axis has trace two. This finite computation uses Gaussian integers and halves, then integer contraction. Z3 checks the ensuing polynomial identity and a counterexample to independent chiral choices. The test inputs for the counterexample are scalar axes in opposite blocks, spanning the linear extension. The physical restriction also differs, for example at M=N=I₄.

## How to use the identity

The two chords have disjoint old endpoints. Each chord transport can be absorbed by a rotation at one old endpoint, used consistently for both occurrences of that chord. The linear Haar identity for each trace is

    E[tr(U V†) U ⊗ V] = (1/2) E[W ⊗ W],

where U,V,W are Haar SU(2) and the two left-hand transports are independent. This follows by the quaternion coordinate second moment and extends to adjoints and conjugates. Both odd rays must be taken in the indicated lift or Haar kills the term. The two endpoint pairs thus use **independent** common matrices W_AB and W_CD in the **same** lift. Per surviving lift the local factor is

    48 / (30² · 2²) = 1/75.

For each old endpoint the ordinary radial factors contribute even multiplicity in each lift. The two occurrences of its chord must therefore select the same lift by parity, also checked as an integer implication in Z3. Sum over the two common choices once for a connected pair of squares. This local positive factor leaves signed determinant coefficients to be computed.

## A diagnostic for two shared centers

When both centers carry both chords, the two independent pair matrices per center leave a relative holonomy. Gauge rotations can set three of the four to I while the fourth remains Haar. Dropping that integral changes the answer. In the selected lift, each old corner needs one additional ordinary incidence. Other occupied vertices of the ordinary graph have degree two away from these corners. Strip off disjoint cycles. The four corners are paired by ordinary paths of even length. We evaluate the shortest representatives here, of length two, in the convention of the [path reduction](../../LAW-0284/chord/README.md).

Use four block rows, the two shared centers and the two path midpoints. Block columns are A,B,C,D. In the first two rows the transports are (I,I,I,I) and (I,I,Q,Q). The remaining rows each have two nonzero blocks (I,V) and (I,W) in their paired columns. Give every nonzero block a separate real variable. All rows and columns saturate, so the requested term is in the absolute square of the full 8 by 8 determinant. Extract degree one at each coherent block, degree two at every ordinary one. Each of Q,V,W enters this coefficient homogeneously twice. The four unsigned quaternion axes integrate it exactly and independently. The permutation recursion encodes exponents in base five since the squared determinant uses each block at most four times. Each determinant has at most 8! unit terms, well inside exact integer arithmetic in the complex representation.

| Pairing | Q=I | Q any imaginary axis | Haar average |
|---|---:|---:|---:|
| AB and CD | 30 | −6 | 3 |
| AC and BD | 30 | 18 | 21 |
| AD and BC | 30 | 18 | 21 |

These weights apply to a single selected lift. The center factors and disconnected ordinary cycles are outside this table. The table checks an assembly step and does not give a partition sign or a propagation amplitude.

Run **bash replay.sh** in this directory with the parent Python environment. The four scripts use the standard library, NumPy and Z3. There are two UNSAT checks and two SAT controls. The angular reduction, geometry, gauge choices and use of these tensors in the full partition remain analytical steps.

## Independent four-site contraction

[Requested check](global.md) · [Evaluator](four.py) · [Full case counts](four.log)

The global study requested an independent check of the first two motifs below. The remaining four are exploratory controls using the same algorithm. No global evaluator source or results were used. Both calculations use the same determinant model. Here each row describes a single center, with four characters for A,B,C,D. An o is an ordinary spoke of degree two, c is a coherent spoke of degree one and a dot is an absent spoke. The pairs AB and CD each share a matrix when coherent. This description assumes one old site per class. The two chiralities are summed, including their equality constraint at a shared center.

| Fixed rows | Contraction |
|---|---:|
| oooo ccoo ccoo oocc oocc | 0 |
| oooo oooo ccoo oocc cccc | 408 |
| oooo oooo oooo cccc cccc | 0 |
| oooo oooo ccoo ccoo oo.. | −276 |
| oooo oooo oooo oo.. ..oo | 1326 |
| oooo oooo oooo oooo | 2106 |

There are no local vertex prefactors, geometric multiplicities or other center terms in these numbers. In each lift all eight old color columns must be occupied in both determinant replicas. Assign each ordinary spoke to a lift, demanding two ordinary spokes per old vertex per lift, reduced to one if the vertex is incident to two coherent entries in that lift. At a given center choose a common subset of the two color rows for the two replicas. Its size is the number of ordinary spokes plus half the number of coherent ones in the lift. Enumerate the two injective lists of old columns for these rows and require their combined multiplicities to match the specified degrees. Each transport occurs twice. Across replicas its integral is δᵢₖδⱼₗ/2, within one replica it is εᵢₖεⱼₗ/2. Retain two column masks and both inversion signs as each new center is appended. Sum disjoint assignments and multiply the two resulting sector weights before summing over lift allocations. Arithmetic is rational throughout.

In the first row equal lifts of AB and CD give −16 each, opposite lifts +16 each. In the second only equal choices are permitted, giving +204 each. The third row vanishes despite the local path factors above. The lift without coherent spokes needs eight ordinary incidences and has only three centers of capacity two. That restriction uses the full four-site assignment. The local paired-path calculation does not require such a completion.

## Exploratory geometry check

[Independent counts](geometry.py) · [Arithmetic](geometry.log)

After finding the fixed-center weights I counted the placements separately on the four-old-site quotient. My first comparison omitted a factor 1/75 when converting the scaled numerator to a relative coefficient. The main calculation identified the issue. At four curvatures there are six volume vertices. Each pair of vertices contributes a denominator 75 after the local reductions, including two such denominators on a single four-curvature center. The denominator for the full coefficient is 75⁵ and that for the unperturbed value is 75⁴. With this correction the two calculations agree.

Each of 12 centers has 16 facets. For one of three class partitions there are eight physical chords per pair of classes. Each belongs to six centers, with four facet choices per center. Exactly 48 complementary pairs of chords can meet in one facet, and each such pair can meet in four centers. The enumeration keeps the displacement on the cover to distinguish parallel links.

| Nonzero population | Placements before doubled volumes | Available centers | Doubled volumes to add | Local numerator factor | Signed contraction |
|---|---:|---:|---:|---:|---:|
| One four-curvature center | 9,216 | 11 | 3 | 16 | 2,106 |
| Two direct pairs | 101,376 | 10 | 3 | 16 | 1,326 |
| One direct pair and two mixed centers | 1,843,200 | 9 | 2 | 4 | −276 |
| One shared center and two mixed centers | 202,752 | 9 | 2 | 1 | 408 |

Each direct pair has its own facet. At a single four-curvature center each repeated chord has the same two physical endpoints in both occurrences. Radial parity also forces the remaining two f spokes of the two copies to agree. The other repeated chord has the complementary classes. Its facet can be chosen independently. Conditional on radial transports the two chord matrices are independent Haar, yielding two ordinary direct factors. Each paired factorial is already included.

For the mixed centers with one direct pair choose one of six ordered class partitions, one of eight chords, two of its six centers, four facets each and any remaining center with any facet for the direct pair. For the shared-center population first choose a center, facet and partition. There are five other possible centers for each partner. Three of the 25 ordered assignments use the same second center and belong to the zero-weight two-shared-center population. The other 22 admit four facet choices per partner.

Multiply each row by the binomial count of background centers times 16 per background choice. The numerator after stripping 75⁻⁵ is 1,249,043,615,318,016. The coefficient of k⁴ divided by the value at zero is 117647488/482625. This assumes the stated population decomposition and local weights. The finite coefficient alone cannot determine the sign at general k.
