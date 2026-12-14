# LAW-0162 · Can visible bundle holomorphy select the proton and Higgs conditions?

**REFUTED in the scanned families.** None of the tested bicubic replacements pairs the Higgs shape normal with the proton shear. The genuine three-term complexes that pass the first stability screen lift every shape direction at the benchmark and force unwanted charged mirrors. No general exclusion of visible SU(4) bundles follows.

**VERIFIED mathematical result.** On a second smooth tetraquadric a product of five stable extension bundles gives thirteen independent obstructions on all thirteen odd shape tangents. Five are minimal in the tested product class at that point. Yet the odd coefficients become independently variable arbitrarily close to the point while the bundles stay holomorphic. The projection has an exact Jacobian proportional to t²⁶. This is a concrete failure of inferring nonlinear selection from the mixed mass matrix.

**UNRESOLVED physics.** Neither construction yields a selected realistic vacuum. The five-factor calculation uses one E₈ and leaves very little anomaly budget. The [visible-sector fallback](fallback/README.md) fails independently. The objective remains unification. The manuscript stays on hold.

## Mechanism and score

**CONDITIONAL physical model.** In the large-radius supersymmetric approximation use the [holomorphic Chern–Simons and Atiyah framework](https://arxiv.org/abs/1107.5076). Holomorphy requires F⁰²=0, with slope polystability for the Hermitian Yang–Mills condition. Linearization sends a shape variation μ to α(μ)=[μ contracted with F¹¹] in H²(End V). Serre pairing with a bundle mode b gives the mixed term ⟨b,α(μ)⟩. Its rank is the number of independent shape combinations tested by this term. It is not the rank of the complete physical potential. The target is a nondegenerate mixed coupling involving the actual Higgs normal and a visible partner changing Δ. At this order the two gauge factors enter by separate traces. A hidden obstruction by itself cannot remove an independent visible shear.

**VERIFIED setup.** In the inherited SU(4) construction the SO(10) visible sector has gauged B−L, three families, four rank-three Dirac matrices, one tuned weak pair and no light triplets at the benchmark. The divisor Δ=bc₁−ad₁=0 suppresses two right-handed dimension-five tensors. QQQL remains rank two. The light-pair equation h(P,f)=0 depends on both shape and bundle. Even selecting shape perfectly would leave two independent target changes at fixed P in the old family. The [actual derivative and exclusion proofs](bicubic.md) use the [polynomial Yukawa framework](https://arxiv.org/abs/0904.2186). These physical labels do not transfer automatically to other bundles.

| VERIFIED test | Shape dimension | Rank | Shape directions unpaired by this test |
|---|---:|---:|---|
| Original bicubic and stable one-sided enlargements | 11 | 0 | all eleven |
| Bicubic relation monads, rows 3,4,6 if exact and stable at the witness | 11 | 0 | all eleven |
| Bicubic positive control, filtered only | 11 | 1 | ten, listed in [calculation](bicubic.md) |
| Original tetraquadric, old twisted extension | 36 | 2 | 23 even and 11 odd |
| Original tetraquadric, union of all sign tests, even incompatible ones | 36 | 12 jointly | 23 even and one common odd |
| New tetraquadric, one maximal extension | 36 | 4 | 23 even and nine odd |
| New tetraquadric, five compatible extensions | 36 | 13 | precisely 23 even |

**VERIFIED certificates.** [Bicubic degree table](relation.log) · [exact relation test](rank.log) · [all 64 original tetraquadric sign and lift choices](tetra/census.csv) · [explicit kernel and null vectors](tetra/basis.csv) · [even representatives](tetra/README.md) · [stack minor −1](tetra/stack.log). Empty families have no assigned rank. All ranks are exact mathematical results within the stated hypotheses.

**VERIFIED tetraquadric count.** A single extension of L⁻¹ by L with each entry ±1 can never hit thirteen. Only two negative entries can give nonzero obstruction. The deck blocks have sizes five and four, and freeness forces at least one pivot in the five. The upper bound of four survives forgetting the filtration. On the new equation the four twisted factors and one ordinary factor embed together in E₈. Their adjoint obstruction maps split off even under arbitrary infinitesimal bundle variations. The five invariant adjoint bundle tangents have dimensions 7,7,7,7,1 before shape pairing. In the mixed block alone 29−13=16 bundle combinations and 36−13=23 shape combinations remain unpaired. All 23 even tangents integrate with the chosen columns fixed. [Full geometry](tetra/README.md) and [minimality proof](escape/README.md). **UNRESOLVED** The rest of the E₈ bundle tangent, other interactions and canonically normalized masses.

## How all thirteen coefficients escape

**VERIFIED exact local family.** Start from the corner-supported equation in [the census](tetra/census.log). Label a monomial by the second-coordinate powers in the four factors, numbered 0 to 3. Keep all sixteen corner coefficients fixed. Write Aᵢⱼ for the 2×2 array with powers one at i,j and powers zero or two on the other two factors in ascending order. Let Z be the 1111 coefficient. Odd coefficients for reflection of factor zero are A₀₁,A₀₂,A₀₃,Z. These are coordinates in a marked slice. Scaling and the four connected diagonal coordinate changes can be fixed using five corners, since all corners are nonzero.

**VERIFIED construction.** Take arbitrary 2×2 matrices M,R,N near the identity and a scalar t near zero. Set
$$
A_{12}=tM,\quad A_{23}=tN,\quad A_{13}=tN^T R,
\qquad A_{02}=-t^2M,\quad A_{01}=-t^2R^TM,\quad A_{03}=-t^2N^TR .
$$
Let C be the 4×4 corner flattening with rows on factors 2,3 and columns on 0,1, ordered 00,02,20,22. Its determinant is −1435428. In row-major vectorization put
$$
v=C^{-1}\mathrm{vec}(A_{01}),\qquad Z=\mathrm{vec}(A_{23})^T v .
$$
For the two minus lifts on 01 use the two columns with initial indices 10 and 12, adding components on 01 and 21 given by tI. For the two on 02 add tR instead. For the plus lift on 01 use column 11 minus the corner combination v. Direct multiplication gives 45 polynomial zero identities. This transports five nonzero kernel classes in the relative restriction complex. The deck lifts persist, the stability bound is unchanged and smoothness is open at the original fiber. The path can break the separate nonfree reflection. It is permitted in the absence of a condition that forces an R-invariant vacuum.

**VERIFIED projection.** Order the parameters by the row-major entries of M,R,N and then t, and the odd outputs lexicographically. At M=R=N=I the determinant of this 13-dimensional projection is
$$
\det J=-\frac{6757}{478476}\,t^{26}.
$$
The twelve quadratic rows give weight 24, the cubic row gives three more and the one t derivative lowers the total by one. [Exact evaluator](nonlinear.py) · [two-prime and Z3 checks](nonlinear.log). Thus rank is zero at t=0 for this projection of transported solutions and thirteen at every sufficiently small nonzero t along the specified arc. The latter image contains open sets arbitrarily close to the origin. No nonzero holomorphic equation in the original odd coordinates alone can vanish on the entire nearby family. This does not say that the image contains a neighborhood of the origin or that other coordinates can be held fixed during the motion. The [simpler drift](escape/README.md) isolates one quadratic coefficient.

**CONDITIONAL physical consequence.** A mixed Hessian can remove all odd infinitesimal deformations at a point while the surviving fields carry the system away from the symmetry locus at higher order. Deciding the vacuum requires eliminating or dynamically fixing the other fields. Counting infinitesimal masses alone gives the wrong answer here.

## Visible fallback and scope

**VERIFIED exclusion.** On the original sign tetraquadric the [independent screen](fallback/README.md) treats SU(5) split lines with one hidden extension or a visible twisted extension plus three lines over the full polarization ray (1,1,t,t), t>1. All 24 remaining signatures have zero tree-level up Yukawa if anti-tens are absent. On this shape h²(∧²V) is 3,7,9 or 17 instead of one. The twisted SU(4) block plus two lines fails the three-family index by parity. The new five-factor example at (10,11,11,11) also excludes a split visible line sum in the other E₈ by the reduced Chern budget. **UNRESOLVED** Fully recombined nonabelian models. No universal obstruction to string unification is inferred.

[Protocol](protocol.md) · [Replay and adversarial ledger](review.md) · [Archive](../../archives/LAW-0162.zip) · [Agent A resume](../../RESUME.md)
