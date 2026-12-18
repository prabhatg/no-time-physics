# Mixed curvature and volume on one simplex

**Independent physical audit.** For one complete 4-simplex, integrate every Spin(4) edge with independent Haar measure and divide the Grassmann integral by the free scalar monomer partition at positive mass m. Use the [parent convention](../../LAW-0281/simplex/README.md) and set L=λ/m⁴, K=κ/m² in exp(λV+κR). The coefficients checked here are

| Coefficient | Z | log Z |
|---|---:|---:|
| L² | 8/5 | 8/5 |
| K² | 96/5 | 96/5 |
| LK or LK² | 0 | 0 |
| L²K² | 1432/375 | −10088/375 |

[Design](design.md) · [Follow-up](extra.md) · [Support and mass tests](cell.py) · [Crossed contractions](distinct.py) · [Log](distinct.log) · [Lean](Pair.lean) · [Axioms](Pair.log)

The fourth row is an additional local test. Pure quartic terms were not needed. The local interaction, normalizations and volume prediction were shared with the main study. No geometry, temperature or clock was supplied to the fermion calculation. These are coefficients of a vacuum functional, with no external spin-two source.

## Quadratic and cubic terms

A rooted volume star uses the determinant of its four f vectors divided by 120. A rooted curvature picks two neighbors j,k as triangle partners and the remaining two ℓ,r for its f spokes. The four orders of these two pairs combine to give σ H_cd fᶜᵢℓ fᵈᵢᵣ /30 where H_cd=ε_abcd F_ab. There are five volume roots and 30 distinct rooted triangles. Every rooted monomial is odd in each of its four star links. Curvature also has one odd chord jk. Independent center flips on links force the XOR of all these supports to vanish. In particular every odd K power vanishes and the only quadratic contributions repeat identical rooted terms.

Set m=1 after rescaling the fields. For the repeated curvature the two f spokes can be set to identity by frame rotations, leaving a uniform triangle holonomy. In a chiral basis each block is an independent unit quaternion. The signed four coordinate axes with equal weights integrate the constant, linear and quadratic moments exactly. This gives E[H_cd H_ef]=2(δ_ce δ_df−δ_cf δ_de). The code checks all six independent entries and verifies that identity holonomy gives zero. The Gaussian source determinant of two spokes is (1+|u|²+|v|²)⁴ by the Clifford relations and a central Schur complement. Differentiating once per occurrence gives a contraction 4·4·3=48 times two Kronecker deltas. Independent exterior multiplication and monomer complementation give Gram matrix 96 I₆ for the six antisymmetric combinations. Hence the coefficient is 6·2·96/(2·30²)=16/25 per triangle. The same determinant with four spoke sources gives 2⁴(4!)²/(2·120²)=8/25 per volume root, as checked in [LAW-0281](../../LAW-0281/microcheck/README.md).

For LK², two distinct curvature roots each have degree at least two in their XOR, impossible in a single star. With coincident roots the XOR must be a volume at that root. The chords must coincide, and the remaining two pairs of spokes must be disjoint. On one simplex this is impossible. Across cells, the four-spoke determinant then contracts ε_cdef E[H_cd H_ef]=0. This cancellation uses independent Haar links and scalar monomers.

## Fourth-order overlap

For L²K², enumerate unordered multisets of the rooted terms. Of 180 parity survivors only 90 can have ≤8 spinor generators and an even count at every site. An initial hand count missed the crossed class of 30. Both classes are included in the table. Introduce a real vector source on each spoke and differentiate the Grassmann generating determinant. All arrows are ordered by their roots, with sign changes from permuting the simplex included. Fix the direct link between the two centers by gauge symmetry.

**Doubled roots, 60 placements.** V is repeated at one center, R at another. The volume center uses all eight generators and must be a triangle partner of R. A free chord gives the H covariance independently. There is one direct edge between the centers and two shared f leaves. For the direct vector t put u=|t|². Denote the three remaining squared volume source lengths by d,l,m′ and the two curvature ones by x,y. Set a=1+d+l+m′ and b=1+x+y. Eliminate the leaves. The two-center Schur matrix has diagonal blocks aI,bI and off-diagonal blocks γ·t+X and −γ·t+X†. The two chiral components of X are independent quaternion sums with squared step lengths lx,m′y. Rotation of a fixed unit vector can be absorbed into its independent Haar link. For quaternion squared norms A,B let C be the real part of the product of the two quaternions after rotation by the direction of t, with the convention in the Schur matrix. The determinant is

    [(ab+u)²−ab(A+B)+AB−2uC]².

The code checks this identity on 256 integer matrix examples. Terms linear in C times any function of A,B vanish by chirality sign reversal. Since E A=E B=lx+m′y, the averaged linear coefficient of u is 4ab(ab−lx−m′y)². Its square-free d l m′ x y coefficient is 88. Dividing by 4!·12 gives 11/36 relative to independent doubled roots. The squared-spoke derivative factors, H covariance and orientation sums are unchanged. These terms contribute 60·(8/25)·(16/25)·(11/36)=1408/375.

**Crossed roots, 30 placements.** Volumes at sites 0 and 1 have one curvature apiece with common chord 23. Leaf 4 is shared. Fix U₀₁=I so f₁₀=−f₀₁. The two reversed spoke signs cancel, as do the two negative simplex signs at root 1. Let P,Q be the two triangle holonomies and W=U₀₃ U₁₃†. They are independent Haar variables by conditioning on U₂₃,U₀₃,U₁₃ and integrating U₀₂,U₁₂. Use the same Schur matrix, now with

    X₂ = γ_b P W Q† γ_b′,       X₃ = γ_c W γ_c′,

where each γ is contracted against its own spoke source. X₄ is independent with Haar chiral blocks scaled by the product of the two source lengths at leaf 4.

To extract one power of each spoke source on leaves 2 and 3, their squared terms in a,b can be dropped. Extract two powers of each leaf-4 vector and four of t. In the determinant above the terms −2ab u²(A+B) and 2u² AB cancel in their contributions proportional to |X₂+X₃|². The surviving terms come from 4u² C² and −8ab u² C, using the second quaternion moment 1/4 on leaf 4. With G=γ·t, the required bilinear in X₂ and X₃ becomes

    u² tr(X₂ X₃†) − 4u tr(G X₂ G X₃).

The second piece vanishes by the independent signs of the chiral blocks of W. The [matrix evaluator](distinct.py) retains it as a null check. The P,Q integrals factor using E[H_ed(P) P], followed by the W cubature. The remaining contractions are the two ε tensors of V, the fourth derivatives in t and a factor 2 for each squared leaf-4 source. Including 1/(120²·30²), each placement gives 4/1875. All four rooted terms differ so there is no remaining factorial. Adding 30 of these and subtracting the disconnected product for log Z gives the stated result.

## Limits and verification

The Haar second moments, Grassmann signs and finite matrix operations are checked using integer and rational arithmetic or exactly representable Gaussian integers. The Schur reduction and channel assignment are analytical. Five Lean statements check the degree bound, saturation, determinant bracket, square coefficient and final sum. Three Z3 exclusions and one degree witness check reduced parity conditions. A degree witness is insufficient to establish a nonzero integral. Run `bash replay.sh` in the parent environment.

The negative connected coefficient subtracts disconnected diagrams. It is neither a negative-norm propagating state nor a proof of tensor exchange. The full complex also has terms spanning multiple simplices. The assignment of dispersion or Einstein response requires a separate gauge-invariant correlation measurement and an analysis of long-distance poles.
