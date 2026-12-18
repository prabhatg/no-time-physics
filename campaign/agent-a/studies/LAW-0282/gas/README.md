# The cycle weight in the axial source integral

**Independent audit.** The proposed two-replica occupation rule, axial Haar hypothesis and forward-root restriction were shared before scoring. The determinant evaluator was derived independently. For one four-edge square at unit sources the exact result is 50. Extrapolating two independent scalar matching channels from all trees gives 49.

[Design](design.md) · [Integer and symbolic evaluator](loops.py) · [Checks](loops.log)

## Hypotheses

Use the [forward-corner model](../plan.md), unit mass after rescaling, one real vector source tₑ on each directed axial bilinear fₑ. All chord holonomies have already been integrated independently of the axial links. In a Euclidean chiral basis γ·t has off-diagonal blocks q and q† with q=t₄I+iΣ tⱼσⱼ. Then q/|t| belongs to SU(2). Write rₑ=|tₑ|. Each Spin(4) link consists of independent left and right Haar matrices. Multiplication by these fixed unit quaternions, taking the adjoint or multiplying by −I preserves their distributions. Zero source follows by continuity.

The hopping generator is anti-Hermitian by the relative minus sign in f. With all positive chiralities first, the normalized mass matrix and determinant are

    [ I    A ]            det(I+AA†) = Σ_{I,J, |I|=|J|} |det A_{I,J}|² .
    [−A†   I ]

The identity follows by principal minors and Cauchy–Binet. A is a matrix of independent blocks rₑ Uₑ, one block from plus to minus and another from the neighbor's plus to the original site's minus. The two blocks are independent with the same radius. Keep their radii separate through the calculation, then identify them. The graph of A is the bipartite double cover of the base graph. For a bipartite base the cover is two disjoint copies. An odd periodic extent can connect the copies. The following argument requires only that A's row and column vertices be distinct.

## Exact coefficient argument

Expand each minor and its conjugate as two matchings of the selected color indices. For one fixed chiral edge each replica uses the 2×2 block zero, once or twice.

* Two uses in one replica exhaust both endpoint color pairs. Summing the two internal permutations gives det U=1, times r². After this regrouping the only matrix-valued edge dependence is a single U entry in a replica.
* A single use must have a matching single in the other replica, since the Haar first moment vanishes. The second moment E[Uᵢⱼ conjugate(Uₖₗ)]=δᵢₖδⱼₗ/2 forces their two color labels to agree. This follows from independent row and column rotations, and unit column norm. Each such edge carries r²/2.
* The two sets of selected color rows and columns agree. For k single edges meeting a vertex the number of ways to assign labels is 2!/(2−k)!, 0≤k≤2. The remaining rows of the minor, if any, are entire pairs consumed by doubles. Sorting single rows and columns to the front has identical parity in both replicas. The remaining assignments permute blocks of size two and hence all have positive sign.

Collect the powers of xₑ=rₑ² on the chiral graph. Every monomial has vertex degree at most two counting multiplicity. A doubled edge standing alone has weight 1. On an open path of p edges the endpoints force single uses. Every vertex on that path then has two color assignments, giving 2^(p+1)/2^p=2. On an even simple cycle the all-single assignment has weight 1. Both alternating choices of doubled edges, one perfect matching per replica, contribute another 1 each. Thus

    coefficient = 2^(number of path components) · 3^(number of simple cycle components).

Double edges and isolated vertices contribute factors of one. The control expression M², for M the weighted scalar matching polynomial with positive monomer and edge weights, agrees on every forest. It gives only 2 for each simple cycle. An axial square on the physical bipartite base therefore gives 50²=2500 at unit radii against 49²=2401. A fixed holonomy can have a signed quartic coefficient before averaging. It is essential that the remaining links are independent Haar variables.

## Independent check

Use a spanning forest to set tree blocks to the identity by row and column basis changes. Residual links stay independent Haar. After regrouping double uses, each link enters at most quadratically in its four real quaternion coordinates. Uniform sampling of the eight signed coordinate vectors integrates these first and second moments exactly. The code exhausts all cubature points.

On the square the full symbolic determinant average agrees on all 26 surviving monomials. Its difference from M² is exactly the product of the four x's. Two overlapping-cycle challenges are K₂,₃ and K₃,₃. The latter uses 4096 matrices per test. At unit sources the averaged value is 1198 against 1156. At edge radii (1,2,3) repeated three times it is 340012 against 305809. The [log](loops.log) gives graph, radii, cubature size, direct average, predicted gas and control. The determinants at these points are real Gaussian integers. A prime field admitting a square root of −1 and larger than the positive determinant's Hadamard upper bound therefore suffices for exact recovery.

This proves coefficient positivity of the source generator under the specified symmetries. Local projection by curvature or volume derivatives is a further step. Shared chord variables, operator insertions that consume a link, a fixed external connection, or more fermion flavors require new checks. No propagation, metric, clock or thermodynamic transition follows from a nonnegative occupation count by itself.

Run `bash replay.sh` with the parent Python environment. This audit uses exact integer and rational arithmetic and SymPy.
