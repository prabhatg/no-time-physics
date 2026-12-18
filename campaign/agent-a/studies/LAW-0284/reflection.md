# From a boundary matrix to a separated norm

[Single-edge forecast](single.md) · [Construction with four holes](positivity/README.md) · [Power and spectrum proofs](Core.lean) · [Finite matrices](Gram.lean) · [Results](modes.log)

For a real singlet O assigned to one half, test the necessary inequality ⟨(θO)O⟩≥0 for a positive inner product under Euclidean reflection. Here θ conjugates the coefficients and reflects the incidence data. Dot products are even under the Clifford compensation for an orientation reversal. This tests a specified reflection and operator algebra. No Lorentzian continuation is assumed. For background on reflection positivity in a different gravitational setting see [Schrader](https://arxiv.org/abs/1510.06376).

## Small quotients

Use the complete k² coefficient of the limiting X=t² f·f two-point function. The one-point function is zero in this limit. At k=0 all single-edge entries are zero. At nonzero k these signatures concern the leading coefficient. Strict signs persist for sufficiently small nonzero k at each fixed size. Higher orders can lift null directions.

| Old sites | Normal | Single edges | Positive | Negative | Null |
|---:|---|---:|---:|---:|---:|
| 4 | (1,1,0,0) | 24 | 17 | 7 | 0 |
| 8 | (1,1,0,0) | 48 | 35 | 13 | 0 |
| 8 | (0,0,0,1) | 72 | 26 | 26 | 20 |

In ray units, the diagonal coordinate x+y has period **two** on both boxes. The proposed open slab was too wide. Take all links with midpoint strictly between 0 and 1, endpoints in the closed slab and nonzero normal displacement. Reflect (x,y) to (−y,−x). The upper seam can translate tangentially, so this is a reflected form with a seam. For the eight-site axis use the same selection in x₄. A half-integer center can be interior but each old vertex is at 0 or 1. The four-site quotient also identifies a simultaneous translation by (1,1,1,1), preventing that axis split. In each reported test the edge sets are disjoint from their reflections. There is **no** wholly interior ray in these slabs. These signs alone would leave a contact loophole.

[Python](modes.py) constructs the forms by permuting rows before restriction. For example edges 16 and 24 in the diagonal tests, or 7 and 38 in the axis test, have zero diagonals and positive cross terms 5922944/11583, 3783008205879832960/4030142118666471 and 243489983285211392/447793568740719 respectively. Their differences have negative norm. [Lean](Gram.lean) separately checks the inertia counts by integer elimination on the actual encoded matrices, up to positive normalization. A pivot d splits a square and leaves sign(d)·(dB−uuᵀ), a positive rescaling of its Schur complement. When all diagonals vanish, add one endpoint vector of a nonzero cross term to the other. Divide out positive common factors. The pivot identity and witness signs have kernel proofs. Native reduction checks the three computations. Matrix generation, congruence invariance and the physical identification are separate assumptions or mathematical arguments.

## Strictly interior single edges on growing boxes

**Analytical result.** Take any even N≥4s+4 with s≥0, n=N⁴/2 old sites. Reuse the [explicit packing](positivity/README.md) with F at height h+1/2, h=2s+1. Set Bᵢ=X on the short edge from F to vᵢ at height h. The point of this extension is to test the elementary singlet itself. Separations can grow in lattice units on both sides of the periodic box. Fix K first, with L=t⁴.

Denote by M the unnormalized reflected four by four matrix multiplied by t^(4−8n). Equivalently divide M by Z/t^(8n) to obtain the Gram matrix of t²B. In a term with 2n−2j volume vertices the power is t^(8−8j). Two insertions require j≥1. At j=1 write a for old-root volumes, m for old monomer pairs, r for curvatures and e for their cost above two old generators each. Then

    3a+4+2m+2r+e=8,   r even,   e≥0,   e=0 if r=0.

The only possibilities are a=e=0 and (m,r)=(2,0) or (0,2). In either case every old class has only two slots left after the volumes. Each diagonal repeats a class and needs four. Thus all diagonals vanish at this order even with curvature. Spatial permutations of the four leaves act as S₄ and commute with the reflection. Consequently

    M = (u + v K²) (J−I) + O(t⁻⁸),     Jᵢⱼ=1.

Here u>0. At K=0 the same positive squared-source determinant weights as in the volume limit apply. To see a strictly positive term, take the completed Euler coloring of the [four-mark witness](positivity/audit.py). Keep one of the two marked edges on each side, deleting the other two. Each deleted edge decreases the degree in one lift at each end. At its old end one unused pair is now filled by the unit mass. Center monomers are unrestricted. No retained degree exceeds two per lift and the colored paths and loops have positive weight. There are n−1 doubled stars. This single term gives u≥8²·75^(1−n). The S₄ action reaches all ordered distinct pairs.

The uniform vector has eigenvalue 3(u+vK²) and its three independent differences have eigenvalue −(u+vK²). The difference B₀−B₁ is centered exactly by symmetry. A one-point function of B is O(t⁻⁶) at fixed K by the same volume count, so connected subtraction changes the scaled matrix only at order t⁻⁸. The [Lean identities](Core.lean) check the four linear combinations and signs. There is at most **one exceptional value of K² per box and separation**. At any other fixed K and sufficiently large finite t the form is indefinite regardless of the sign of v. An exceptional cancellation would only remove this leading witness. No restoration theorem follows. At K=0 the signature is (1,3,0). The limiting unrescaled norm tends to zero, so the finite-t quantifier matters.

For an explicit sufficient window use T=(258048)^(4n), η=75^(−n) and q from [the absolute bound](positivity/README.md), so 2^(4q)>16·256⁴ T/η. For t≥2^q, |K|≤2^(−2q) the entry error from the K=0 leading value is at most 256² T (K²+t⁻⁸)<η/8 by summing absolute terms. The scaled denominator stays positive. At N=4 one sufficient q is 2510. These extremely loose sizes are existence bounds.

## Which part fails?

The six **products** of two edges give (3,3,0) already at k=0 in the strong limit on the same strict geometry. The elementary result above goes beyond that test. Volume saturation alone suffices. Turning curvature off, reversing either coupling by the sign symmetries, or changing a common real normalization cannot resolve the problem. For m=1 the weak monomer point L=K=0 gives zero cross correlations on these disjoint supports by factorization and a positive semidefinite reflected form of rank at most one including the identity. This is a silent control. Positivity for a dynamical phase elsewhere, for an altered reflection, or for a projected physical algebra is open. There is no volume-uniform lower bound on the negative norm or a continuum exclusion.
