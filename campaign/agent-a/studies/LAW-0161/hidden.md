# A hidden singlet missed by the polynomial presentation

**VERIFIED scope.** Fix the smooth free bicubic and the [four hidden constructions of LAW-0159](https://github.com/prabhatg/no-time-physics/blob/70fc6b64479668b7be3f6cf1c16a956dbc9326a2/campaign/agent-a/studies/LAW-0159/mixed.md). Vary the shape in the open free locus and the three pair directions in the locus of pairwise independence and surjectivity. Let D=(1,1), let A=O(−D)², B=O⁶ and C=O(D)². The bundle U is the middle cohomology of A→B→C, with arrows Ωβᵀ and β. The pairs of β columns are vᵢ times opposite-character linear forms
$$
U_{r,d}=\sum_j \omega^{rj} x_j y_{j+d},\qquad U_{-r,-d},\qquad \omega^2+\omega+1=0.
$$
Indices i=0,1,2,3 denote (1,0),(0,1),(1,1),(2,1), respectively. Pick three. A fixed ordered triple uses v₁=(1,0), v₂=(0,1), v₃=(1,1) at the benchmark. The earlier stability proof only needs independence of each direction pair and a surjection. Changing directions without collapsing minors leaves that test intact. We use the E₇-preserving singlet sector of the index-one embedding. Hidden 56s are charged, with zero expectation values in this question.

## Counting the fields

**VERIFIED.** The invariant hidden bundle tangent is H¹(End₀ U) on the quotient. For rank two and a symplectic form the adjoint is Sym²U. Apply the graded symmetric square to the three-term complex in degrees −1,0,1. In order the terms are
$$
\Lambda^2 A,\quad A\otimes B,\quad (A\otimes C)\oplus\mathrm{Sym}^2 B,\quad B\otimes C,\quad\Lambda^2 C.
$$
This computes the derived symmetric square because the terms are locally free, the complex is exact at both ends on X and the symmetric projector splits. The hypersurface equation gives an ambient Koszul column of degree −1 twisted by −3D. No local freeness off X is required.

**VERIFIED.** Only the bottom and top cohomology rows survive. The invariant H⁰ row in degrees 0,1,2 has dimensions 7,12,4. The first seven are the four multiplicity entries and the three opposite pairs in B. Every middle character has one opposite coordinate bilinear and two target rows. The last four are the invariant monomial orbits in degree (2,2). The ambient H⁴ row is dual in complex degrees −3,−2,−1. The zero row map has rank seven by stability and the last map has rank three. Its image is spanned by the three products UᵢU₋ᵢ. For the orbit order in [transfer.log](transfer.log) the four available columns, displayed as rows, are
$$
(1,0,-1,0),\quad (0,1,1,1),\quad
(0,1,\omega^2,\omega),\quad (0,1,\omega,\omega^2).
$$
Every triple is independent. Consequently the row itself gives 12−7−3=2 ordinary tangent classes. They are realized by varying the three vectors, modulo a common GL₂. In the equivariant infinitesimal complex, the three symplectic changes of basis of the middle pairs rescale opposite columns inversely. They do not identify new equal-column variations. This leaves six vector coefficients minus four. Pairwise independence ensures the GL₂ action is free.

**VERIFIED.** The dual row can add just one class in total degree one. Its obstruction is a map from the one-dimensional kernel at (−3,4) to the one-dimensional cokernel at (2,0). This is d₅ on the ambient double complex, or d₄ when already on the threefold. The invariant H¹ dimension is three if this map is zero, two otherwise. A third first-order class need not be an extra modulus.

## Computing the obstruction scalar

**VERIFIED algorithm.** The function φ annihilates the three products. Normalize its first orbit value to one and assign the same value on every translated monomial. The three-element orbits have equal size. The input to H⁴ has coefficients φ(m) on Laurent monomials of exponent −1−m in each coordinate, valued in Λ²A and in the negative Koszul column. This is precisely the dual surviving class. The final scalar applies φ to the last global section.

**VERIFIED.** [transfer.py](transfer.py) implements the product Čech complex of the two standard plane covers. Each monomial has a mask of indices where it has negative exponent. A chart set must contain that mask. With a proper negative mask choose a vertex outside it. The simplex contraction removes the chosen vertex with its alternating sign whenever possible. With empty negative mask retain the diagonal global section from the pivot, and with full mask retain the top class. The product homotopy is the first homotopy plus the first projection followed by the second homotopy. Both surviving projections have even degree. The horizontal differential applies the arrows by the graded Leibniz rule, or multiplies by P with the Koszul sign. Alternate five horizontal maps and four contractions. A consistent overall sign is immaterial to the zero test. All four lift equations, closure and differential squares are checked explicitly in both pivot orders at the benchmark.

**VERIFIED exact polarization.** A nonzero path must apply P once and both A→B→C maps twice. For one column path the two labels are paired by Ω, giving two copies of the same two-vector. Antisymmetry at the A and C ends yields a squared minor of two distinct vectors. The contractions are independent of these multiplicity labels. Thus, writing pᵢⱼ=det(vᵢ,vⱼ), the most general scalar is
$$
\mathcal D=\sum_{i<j}p_{ij}^2\,L_{ij}(P).
$$
The same-pair terms vanish. [exact.py](exact.py) extracts each coefficient by suppressing the other column pair in the transfer, without treating the resulting complex as a new physical bundle. It uses the original φ. These are coefficient extractions from the same cochain expression.

**VERIFIED exactness bound.** Pack the 12 equation coefficients in radix 2⁶⁴. Send ω to B=(2⁶⁴)¹³ modulo B²+B+1. The resulting arithmetic is a ring map. For any input coordinate there are at most 12 initial monomials, five choices of the equation step, three equation terms, at most 24 arrow choices per remaining step, and at most four output charts per contraction. Each path contributes a signed cube root of unity including the two φ factors, so each reduced integer component is bounded by 12·5·3·24⁴·4⁴ < 2⁶³. Thus both packed integers are smaller in absolute value than B/2 with a full guard digit. Centered decoding recovers the exact signed coefficients. [jump.csv](jump.csv) contains all 144 pairs of integers. Reconstructing the unpolarized scalar also agrees with the opposite pivot at the input P and both field reductions. [Lean](Factor.lean) checks products of all the reported factors, the evaluations and nonzero tests. It does not implement the Čech transfer.

## A fixed-point factorization

**VERIFIED result.** For each triple the three linear forms are proportional to a single evaluation of the shape. Define
$$
p_k=((1,1,\omega^{-k}),(1,1,\omega^{k})),\qquad e=((1,0,0),(1,0,0)).
$$
Each pₖ is fixed by a cyclic permutation combined with opposite phases. The point e is fixed by the phase generator. Their translates give the same evaluation at the chosen normalization. Freeness forces all four evaluations to be nonzero.

| Triple | Evaluation | Coefficients of the three squared minors in lexicographic order | Invariant tangent dimension at benchmark |
|---|---|---|---:|
| 012 | P(p₁) | 3, 3+3ω, 3+3ω | 2 |
| 013 | P(p₂) | −3, 3ω, −3ω | 2 |
| 023 | P(p₀) | −3−3ω, −3ω, −3 | 2 |
| 123 | P(e) | −9−9ω, 9ω, 9 | 3 |

**VERIFIED.** The products of these factors give the normalized d₅ scalar. [Enumeration](factor.py) and [results](factor.log). The originally suspected identically zero differential in 123 is **REFUTED**. At the benchmark its three coefficients sum to zero. With v₃=(1,t) the third row of vectors has minors squared 1,t²,1. For 123 the result is 9ω P(e)(t²−1). At t=1 the derivative is 18ωP(e), nonzero. More generally the three nonzero coefficients give a smooth conic in the projective minor plane in every case. Every projective nonzero triple of minors is realized in Gr(2,3). The conic meets the torus where no minor vanishes. The residual sign identifications are finite and locally free on this torus after dividing out the common sign. Thus the jump is simple on each allowed locus. It cannot be forced by tuning the shape alone inside the free quotient.

**VERIFIED obstruction argument.** Let u be a hidden presentation coordinate normal to that conic. Over its infinitesimal disk eliminate all constant-rank pairs in the total complex. The remaining transverse differential is multiplication by the scalar above up to invertible frames. Differentiating it in u sends the extra generator X to a nonzero class in H²(End₀ U). Equivalently this is the connecting obstruction to lifting X when deforming the bundle in direction u. For fixed threefold the Dolbeault differential varies by the bracket with the deformation of the connection. Thus the class is [u,X]. The trace pairing with another bundle direction is cyclic, and the cubic on degree-one classes is symmetric.

**VERIFIED.** This class pairs trivially with the two ordinary presentation directions because their mutual brackets vanish in cohomology, by their common unobstructed family. Equivariant Serre duality is perfect, so it must pair nontrivially with X. Cyclicity then gives ⟨u,[X,X]⟩≠0. Adding any ordinary direction to X cannot cancel that projection. In particular the extra pure bundle tangent is obstructed at second order. This is a local statement at fixed shape and other charged fields. The [superpotential interpretation](https://arxiv.org/abs/1806.08367) uses the usual holomorphic Chern–Simons description. Its physical use in the full theory is conditional as explained in [the main report](README.md).
