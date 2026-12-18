# A separated polarization test

[Initial protocol](plan.md) · [Direction extension](tensor-plan.md) · [Packing](packing.py) · [Gram and projections](tensor.py) · [Exact log](tensor.log) · [Lean](Pair.lean)

## Rule and support

Keep the [original coned D₄ action](../LAW-0283/strong.md), normalized independent Spin(4) Haar links, unit fermion mass, exp(t⁴V+KR), zero external phase. First fix even side N≥8 and finite K. Take t large on each box. The normalization X=t² f·f and [time reflection](../LAW-0284/reflection.md) are unchanged. The reflected dot product is real and even. Requiring an even number of X readings is an additional restriction. Fermi parity already permits each X.

Choose two distinct positive odd heights 0<a<b<N/2. At height h use the center F=(½,½,½,h+½) and leaves (yᵢ,h), with yᵢ equal to 000,011,101,110 in order. Write Xᵢ(h) for that edge reading. Permit ordered states Bᵢⱼ=Xᵢ(a) Xⱼ(b). Under θ the two reflected centers occupy −a−½ and −b−½. Every entry of the Gram matrix uses four distinct heights on supports strictly away from the reflection planes. By increasing a,b and N, gaps can grow without bound in lattice steps.

## Why every complementary entry has one common positive weight

At the highest power after division by t⁸ⁿ with n=N⁴/2, four marks leave n−1 doubled volume stars and one available pair per old class by [old saturation](../LAW-0285/separation.md). Reflection preserves the class. The four yᵢ at odd heights belong to distinct classes. Therefore the only allowed entries have i,j,k,l all distinct.

Start with the [two-against-two vacancy construction](../LAW-0284/positivity/README.md). Integer centers aim along spatial axes with sign positive at even coordinate and negative otherwise. Aim upward on columns y₂,y₃ and downward elsewhere. Remove centers 0 and (1,1,1,1), add the half center at (½,½,½,−½) pointing to the three spatial unit vectors and (1,1,1,0). Flip the vertical ray at (y₁,0) upward. The four holes are now at heights −1,−1,+1,+1. Move the holes to −a,−b,+a,+b respectively by reversing the intermediate vertical spokes at even heights on their own columns. The new marked centers have degree one. Attach all four to a dummy tip, orient Euler tours, and discard the dummy edges. The remaining two-color allocation is admissible. As in the parent, the chosen term is positive and all other allowed terms are nonnegative. Exact checks cover all ten height pairs at N=8,12,16 in [packing.log](packing.log).

Signed spatial permutations around the common center with an even number of sign flips give all 24 permutations of the leaves. They commute with θ and preserve the zero-phase integral, with Clifford compensation for orientation reversal. Write c for the common limiting normalized entry. One filling gives c≥8⁴·75/Gₙ>0 with Gₙ the unmarked color count. Thus

    Gᵢⱼ,ₖₗ = c · 1{all four labels distinct}.

The four repeated-label vectors and six antisymmetric vectors are null. On the six normalized symmetric distinct pairs the matrix exchanges complementary pairs with weight 2c. The three exchanges give inertia (3,3,10). Nonzero signs persist at sufficiently large finite t per box. Nulls can lift. Two-mark means vanish in this limit, so connected subtraction does not change the leading result.

## Polarizations for arbitrary directions

Set sᵢ=2yᵢ−(1,1,1). Encode a traceless real spatial strain h by weights Wᵢⱼ=sᵢᵀh sⱼ. Absolute normalization is fixed before testing. A complementary pair shares a coordinate axis a. Its off-axis coordinates b,d have opposite signs between its endpoints. The two complementary W values are 2(hₐₐ±hᵦ𝒹). Summing all ordered permutations gives

    Wᵀ G W / (32c) = Σₐ hₐₐ² − Σᵦ<𝒹 hᵦ𝒹²
                    = (3/2) Σₐ hₐₐ² − tr(h²)/2.

For an orthonormal spatial triad (u,v,n), take h₊=uuᵀ−vvᵀ and h×=uvᵀ+vuᵀ. These are transverse to n and have squared Frobenius norm two. Define D with columns equal to their diagonals. The two-state form divided by 32c is M=(3/2)DᵀD−I. Put (x,y,z)=(n₁²,n₂²,n₃²) and S=x²+y²+z².

The squared norm of row i of D is (uᵢ²+vᵢ²)²=(1−nᵢ²)². Its minor on rows i,j is 2(uᵢvⱼ−uⱼvᵢ)(uᵢuⱼ+vᵢvⱼ), equal up to sign to 2n₁n₂n₃. Cauchy–Binet gives det(DᵀD)=12xyz. Consequently

    tr M = (3S−1)/2,         det M = 27xyz − (1+3S)/2.

Because 27xyz≤1 and 3S≥1 with equality together only for x=y=z=1/3, the determinant is strictly negative away from the body diagonals. On those diagonals both trace and determinant vanish, hence M itself vanishes. The [Lean proof](Pair.lean) checks the polynomial identities, determinant reduction, strict inequality on the real simplex and null conclusion. Orthonormality, physical embedding and graph construction are mathematical inputs. Direct integer projection checks 578 directed primitive normals with components in [−4,4]. All 570 off the body diagonals are indefinite, all eight others null. The count is a check of a continuous proof.

The result restricts this local strain embedding. The labels n are directions in a supplied spatial frame, without a momentum sum or Lorentzian continuation. For an axial direction, independently scaling the diagonal and off-diagonal channels leaves opposite signs or loses a polarization. Nonlocal observables or a different phase remain possible.
