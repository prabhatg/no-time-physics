# Two marked bond lengths in the mixed integral

**Local response audit.** Use the charge-neutral even Grassmann insertion Qₑ=fₑ·fₑ. It is invariant under independent local frame rotations. Reversing a link rotates f and changes its sign, leaving Q unchanged. Thus each undirected edge may be oriented to match its star. This test measures derivatives of the normalized Euclidean partition. It does not stipulate a positive probability density for a squared length.

[Forecast](design.md) · [Exact weights](local.py) · [Checks](test.py) · [All local coefficients](test.log)

## Which motifs survive?

Each Q uses its link twice. All Haar center parities of the unmarked action therefore remain valid. At total order two the two interactions must have identical odd edge supports. For a simplicial complex with no duplicate simplices a four-edge volume star determines its root. A five-edge curvature motif has a unique vertex of degree four plus a triangle and two outer rays. The mixed λκ coefficient vanishes. In a non-simple complex combine signed duplicates before squaring.

For a doubled curvature insertion, its three triangle edges differ from both rays. At most two edges are marked. Integrate any remaining unmarked triangle edge first. Conditional on every other link the triangle product is Haar, even if marks touch the other two triangle edges. The [curvature contraction](../cell/README.md) then gives the two-ray Gram determinant divided by 900, including the exponential factorial. For a doubled volume the four-ray determinant squared is divided by 2·120². These identities use the original simplex normalization.

## Marked generator

At unit mass the [chiral source generator](../gas/README.md) depends separately on xₐ=|tₐ|² on each edge. For a star S of s spokes and a multiset B of zero, one or two marks define kₐ=1[a∈S]+count_B(a). Let Zₖ be the coefficient of the corresponding monomial of this normalized generator. Then the **raw** response moment is

    Mₛ(B) = cₛ Zₖ ∏ₐ 4^(kₐ) kₐ! (kₐ+1)! ,
    c₀=1,  c₂=1/1200,  c₄=1/307200.

To see this, average the differential insertion over independent source-space rotations before applying it to the radial generator. For each squared mark the angular factor is one. The average two-ray Gram determinant of unit vectors in four dimensions is 3/4. The four-ray squared determinant average is 4!/4⁴ by independent second moments. These factors multiply the star prefactors above. They apply also when both marks coincide with a single spoke. What remains is the product of radial Laplacians. In four dimensions Δ|t|^(2k)=4k(k+1)|t|^(2k−2). This reduction only applies to marks with even edge parity and the specified radial insertions.

Without a star the mean is 32. The bare connected covariance C₀ equals 128 for identical edges, −256 for different edges with one endpoint in common and zero for disjoint edges. In particular a large signed covariance on neighboring edges can already be present in a theory with no interacting propagation. The first-order change *per doubled motif*, with the squared coupling factored out, obeys

    δμₑ = Mₛ(e) − 32 Mₛ(∅)
    δCₑᶠ = Mₛ(e,f) − 32[Mₛ(e)+Mₛ(f)] + [1024−C₀(e,f)] Mₛ(∅).

This subtraction takes account of both normalization and the change in the squared mean. The activity Mₛ(∅) is 16/25 for curvature and 8/25 for volume. At m>0 the unit-mass means and covariances acquire factors m⁻² and m⁻⁴, respectively, with couplings λ/m⁴ and κ/m².

## How the coefficients were checked

In [local.py](local.py) label the center 0, leaves 1 through s, and any other vertices above s. The functions `mu(s,e)` and `delta(s,e,f)` use undirected integer endpoint pairs and exact fractions. The check exhausts 26 inequivalent two-ray and 30 inequivalent four-ray topologies including coincident marks and disconnected diagrams. All relabelings on up to four outside vertices agree, and disconnected cumulants vanish.

An independent enumeration uses two matchings on the chiral double cover, assigning each occurrence to an orientation and replica. Each simple cycle contributes one more weight than the two matching assignments. A square through the center, two leaves and a common outside vertex contributes 2 extra units for a two-ray star or 4 for four rays. For the latter, the two remaining spokes must use the opposite center copy. They have two allowed matching assignments. If that outside vertex is already a leaf, its direct spoke to the center cannot avoid the occupied chiral endpoints. A square-only check initially missed one four-ray case. Marks between two disjoint pairs of leaves form two triangles in the base. These join into a six-cycle through both copies of the center in the chiral cover. Two choices on each triangle add 4, changing 136 to 140. The original chiral coefficient routine already included that term.

The [table](test.log) writes one edge per two-digit pair, then the two-matching count, cycle correction, raw marked moment, both mean corrections and the connected correction. These coefficients are local and dimensionless in monomer units. The full lattice multiplicity and Fourier geometry are separate inputs.

Run `bash replay.sh` in this folder with Python 3.12. Only standard-library arithmetic is used.
