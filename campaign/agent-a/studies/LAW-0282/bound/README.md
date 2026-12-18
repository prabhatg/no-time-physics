# A volume-uniform exclusion for the full mixed theory

**Independent mathematical audit.** Take the [full simplicial action](../../LAW-0281/simplex/README.md) with couplings λ, κ to V and R as normalized there, plus one scalar mass m>0 per site. Include every incidence and integrate all links. For periodic Freudenthal complexes with N≥4 the following conservative sufficient condition excludes a divergent connected two-point susceptibility of the local metric probe, uniformly in N.

    w = 4096 |λ|/m⁴ + 3072 |κ|/m² ≤ 1/6100.

For Qᵢ(j,k)=Σₐ fᵃᵢⱼ fᵃᵢₖ with j,k neighbors of i, and d the shortest edge distance between the two **supports**,

    |⟨Q_A Q_B⟩ − ⟨Q_A⟩⟨Q_B⟩| ≤ 986911.342592 m⁻⁴ 2⁻ᵈ.

This covers a real mixed point m=1, λ=κ=10⁻⁸. The asymptotic decay length defined by the envelope is at most 1/ln 2 ≈ 1.443 edge steps. The prefactor is large. This is a sufficient exclusion at weak couplings, with no extrapolation to m=0 or to a phase transition. It uses no mean frame or truncation in the couplings.

[Design](design.md) · [Lean](Tree.lean) · [Proof dependencies](Tree.log) · [Exact arithmetic, Arb and Z3](check.py) · [Results](check.log)

## 1. What factorizes?

Divide every finite-volume integral by the independent mass-only partition function. Rescale both ψ and ψ̄ by 1/√m. Each f in the original variables then carries 1/m. For fixed unitary links the coefficient matrix of a component of the rescaled f, acting on the two endpoints, is

    [   0          γₐ U  ]
    [ −U† γₐ       0    ].

It is unitary on its eight-dimensional support and is a sum of eight rank-one matrices with unit left and right vectors. An expectation of a product of rank-one bilinears in the unit-mass Berezin Gaussian is a determinant of their scalar products, up to sign. This follows by giving the bilinears independent scalar sources, applying the finite determinant identity det(I+AB)=det(I+BA), and extracting the multilinear coefficient. Gram's inequality bounds its modulus by one even with repeated sites. Consequently products of k components have expectation bounded in modulus by 8ᵏ at fixed links. This bound also holds with a simultaneous product of other components by including them in k. No positive fermion probability distribution is assumed.

Each Fᵃᵇ coefficient has modulus at most 2 by the unitary trace bound. The two cell costs follow from 8⁴ and 24·2·8² after counting permutations in V and R. An insertion costs at most b=4·8²/m². For a complex interaction multiplier u with |u|≤2, expand one factor per simplex Δ,

    B_Δ = exp[−u(λV_Δ+κR_Δ)]−1.

The exponential terminates in finite Grassmann degree. The preceding bounds inside the joint product yield |⟨∏ B_Δ⟩₀|≤aᵏ for k distinct selected cells, a=exp(2w)−1. Additional probes multiply this by at most b per probe. The same bounds hold after normalized Haar averaging. Vertex-disjoint groups factor because they share neither generators nor links, all terms even. Cells touching at a single vertex already require connected bookkeeping.

A **failed independence rule** would average every shared triangle twice. A fixed component Fᵃᵇ has mean zero and second moment 1/2 for an independently Haar-distributed triangle product. For a≠b the fixed γₐγᵦ belongs to Spin(4). Absorb it into the Haar element. Each chiral trace is twice the scalar component of a uniform unit quaternion, with scalar variance 1/4. The two chiralities are independent. The exact cubature uses the eight signed axes in each quaternion space. An initial cubature omitted the factor two in each trace and failed the second-moment check. Repeating an entire plaquette in an interaction is not equivalent to drawing new links.

## 2. Uniform control of the denominator

Use a site-deletion argument related to [Bissacot, Fernández and Procacci on subset polymers](https://arxiv.org/abs/1002.3261) and [Fernández and Procacci on cluster bounds](https://arxiv.org/abs/math-ph/0605041). Here is the recursion specialized to this model.

For X a set of sites, Z(X) uses only full cells in X and is normalized to one at zero interaction. Expand the product of (1+B_Δ) into subsets. Each connected component P of selected cells, using intersection at a vertex as adjacency, has weight z_P=⟨∏_{Δ∈P}B_Δ⟩₀ on vertex support S(P). Distinct components have disjoint supports. Delete a specified site v. The exact identity is

    Z(X) = Z(X∖{v}) + Σ_{P touching v} z_P Z(X∖S(P)).

There are 24 oriented cells per cube and five vertices per cell, hence 120 incident cells per vertex by translation symmetry. From a root site explore every selected incident cell not already visited in a fixed order. Record it in that site's incidence slot. It creates at most four new vertex records. For previously seen vertices leave the corresponding subtree empty. Starting from the labeled root and following the recorded incidence slots recovers every selected cell. Dropping the constraints of consistency and non-repetition only enlarges the positive weighted count. The same encoding with s specified roots includes any collection whose every component meets that root set, bounded by a forest of s such trees.

Set C=6/5, T=7/6. Assign each selected cell cost a C⁴. With T₀=1 the unrestricted depth recursion is

    T_{n+1}=(1+a C⁴ T_n⁴)¹²⁰.

Since exp(2w)≤1/(1−2w), a≤1/3049<1/3000. The rational inequality (1+(7/5)⁴/3000)¹²⁰<7/6 bounds the entire recursion by T. A connected P with k cells containing v covers at most 1+4k sites. Inductively assume smaller Z's are nonzero and |Z(Y∖{j})/Z(Y)|≤C. Divide the deletion identity by Z(X∖{v}). All additional deletions cost at most C⁴ᵏ. The modulus of the nonempty sum is at most T−1=1/6. Hence |Z(X)/Z(X∖{v})|≥5/6, completing the induction from Z(∅)=1. The zero-free disk and the bounds hold for arbitrary subsets, including disconnected ones.

For an insertion O on s vertices, sum all components meeting that set first. The remainder contributes Z with both the support and the newly visited vertices deleted. Its quotient by Z(X) costs at most Cˢ C⁴ᵏ. The forest bound gives |⟨O⟩|≤b_O(CT)ˢ, where b_Q=b and b_{QQ}=b². This also works for overlapping probes with their union as root set. Thus the connected function is analytic and bounded by 2b²(7/5)⁶ throughout |u|≤2.

## 3. A distance costs interaction order

Give two sources and each cell independent formal coefficients. Their mixed source derivative of log Z is the connected correlation. A coefficient supported on disconnected groups separating the sources vanishes. To see this, set every unused coefficient to zero. The partition function factors on these groups, and its formal logarithm has no mixed term. Each selected simplex can advance a connecting chain at most one graph edge, since every two simplex vertices are neighbors. A chain joining supports at distance d therefore needs at least d cells, including when cells may have repeated powers. After specializing to u, the connected function has a zero of order at least d at the origin. Apply the maximum modulus principle to the connected function divided by uᵈ with the removable singularity filled in. Its value at u=1 satisfies the bound above.

A translate of a fixed local probe by periodic sup distance r has d≥r−2. Each graph step changes each coordinate by at most one. The number of translates at r≥1 is bounded by (2r+1)⁴−(2r−1)⁴. Summing min(1,4·2⁻ʳ) against this count plus the origin gives 6705. The absolute susceptibility per origin is therefore bounded by 6,617,240,552.07936/m⁴, also bounding every real-momentum Fourier component. The absolute bound extends by linearity and the triangle inequality to fixed finite linear combinations including trace-free probes. At fixed m inside the stated domain a massless pole with nonzero overlap in such a channel is impossible. A point with d=0 or a probe orthogonal to a proposed mode cannot establish a mass gap in every sector.

As a sensitivity check, at λ=κ=0 the joint source determinant for two distinct rays from i is (1+|t|²+|s|²)⁴ at unit mass. Differentiation gives diagonal Q mean 32/m² and variance 128/m⁴. For two different leaves the mean is zero and variance 192/m⁴. The connected channel need not be identically silent. At w=1/3050 the fixed tree test fails. This says nothing about the actual existence of a pole there.

**Verification and limits.** Lean checks the majorant arithmetic, fixed bound, depth induction, ratio/deletion estimates, graph-distance algebra and shell telescoping. The determinant, tree encoding, factorization and complex analysis arguments above are analytical. Small N incidence checks, exact Gaussian controls, interval evaluations and three UNSAT with two SAT reduced checks are reproducible with `bash replay.sh`. The model uses combinatorial steps only. An embedding, physical elapsed time, signal velocity or the emergence of proper distance cannot be inferred from this bound.
