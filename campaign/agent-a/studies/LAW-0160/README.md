# LAW-0160 · Which vacuum mechanisms survive?

**REFUTED in the tested model.** Pure and mixed worldsheet instantons cannot select the Higgs equation h=0 or the proton condition Δ=0 in the completed bicubic under the usual protected linear sigma model prescription. The singlet superpotential contribution vanishes in every positive bidegree. A different prescription keeping only the mixed graph contribution fails independently. Its two-variable superpotential has no supersymmetric Minkowski point anywhere on the tested slice.

**VERIFIED mathematical advance.** There is a compact geometric realization of the two deformation pairs sought in LAW-0159. On a smooth tetraquadric quotient a nonzero Atiyah obstruction pairs two shape directions with two bundle directions with mixed determinant 10/17. An exact family shows how varying an additional extension modulus defeats a stronger interpretation of this result.

**UNRESOLVED.** No single geometry here has both that mechanism and the inherited SO(10) particle sector. Physical predictions require a consistent identification of the low-energy operators and measure. Unification remains primary. No experimental discovery, spacetime emergence result or manuscript change.

## 1 · Resolving the two instanton answers

**VERIFIED inputs.** Use the [LAW-0159 completion](https://github.com/prabhatg/no-time-physics/blob/70fc6b64479668b7be3f6cf1c16a956dbc9326a2/campaign/agent-a/studies/LAW-0159/mixed.md) of the free bicubic quotient. The SU(4) visible kernel and the four hidden SU(2) choices saturate the ordinary Chern budget in the stated embedding. Write D=(1,1). The visible targets have charges D and 2D. The hidden complex has a left term O(−D)². Use ordinary negative charged chirals for that term, with Fermi constraint E=ΩβᵀΣ and dual J=βᵀp. The alternating pairing makes E·J=0. No charged fermionic gauge redundancy is imposed.

**VERIFIED response to [Agent B #350](https://github.com/prabhatg/no-time-physics/pull/350).** The three [Bertolini–Plesser checks](https://arxiv.org/abs/1410.4541) motivate the following explicit gate. Their equation (2.9) assumes a trivial left term, so we also give the charge argument for the actual field content.

| Check | Result in the geometric chamber |
|---|---|
| Classical nonsingular locus | With positive FI levels and spectator mass on, both coordinate triples are nonzero. P=0 cuts out the smooth threefold. Surjectivity of the visible and hidden maps on X forces p and Σ to zero. There is no extra classical scalar branch there. |
| Negative-charge scalar zero modes | All target vectors lie on the interior ray D or 2D. For flux (a,b) with d=a+b and a,b≥0, spin-twisted degrees are −1−d or −1−2d. None has a section. |
| Spectator and compactness | The effective negative chiral sum is 7D against hypersurface 3D. Their difference 3D−7D lies outside the closed quadrant. S has charge +4D. Its mass sets it to zero. Even if retained, the coordinate and S charges form a pointed cone. |

**VERIFIED.** This checks the bosonic compactness and charge conditions. It leaves a possible quantum assumption about the UV and IR theories. We use the positive chamber with S massive, where the diagonal is allowed. For the massless control take a generic adjacent level to exclude the S-only stabilizer. No claim about other phases.

**VERIFIED fixed-E calculation.** [ward.py](ward.py) checks the gauge and twisted indices. Assign auxiliary charge one to the six coordinates and six visible middle Fermis, zero to hidden middle Fermis, +2 to hidden p and −2 to Σ. All other charges vanish. The hidden E interaction is neutral. The mixed gauge anomaly vanishes. In the half twist, the chiral index of charge vector q and superfield R charge r is q·(a,b)+1−r. The Fermi measure has the opposite sign on q·(a,b)−r. Thus the measure weight is
$$
3(a+1)+3(b+1)-3(a+b)-4d+4d=6 .
$$
The holomorphic interaction weights are 2 and 4 for the visible rows, 4 for hidden J and 6 for P. E, its conjugate and the spectator mass can be kept fixed. No nonnegative combination neutralizes +6.

**VERIFIED independent simplification.** The [physical audit](physics/audit.md) found a rotation of just the two visible p fields and the hypersurface Fermi, each of weight one. The mixed gauge anomaly cancels by −D−2D=−3D. The measure now has weight −d−2d+(3d+1)=1. Keep **all hidden interactions on**. Scale just the visible J and hypersurface by u. Both have weight one. The FI gaugino insertions are neutral. The two computations agree without taking a singular hidden-bundle limit.

**CONDITIONAL worldsheet conclusion.** In the supersymmetric half twist the conjugate u derivative of the unnormalized FI three-point function is a scalar-supercharge variation at fixed E. This is the [Beasley–Witten](https://arxiv.org/abs/hep-th/0304115) holomorphy argument. Assume a symmetry-preserving regulator and the protected correlator prescription with no extra surface term. At u=0 there is a compact space of polynomial maps and no new noncompact bosonic zero modes. Integrate any additional fermion zero modes before dividing by any determinant. In this prescription the integral is regular there. Covariance under a phase λ requires F(u)=λF(λu). The only possible Laurent weight is −1. Regularity excludes it. This proves vanishing order by order and by continuation on the nonsingular component. No cutoff in insertion order, degrees or covers enters. The permitted pole in [the control](ward.log) explains exactly why regularity matters.

**CONDITIONAL.** The standard identification of FI correlators with third derivatives of the singlet superpotential kills every positive degree separately. At least one of a³,b³ is nonzero. On the free quotient, spheres lift and a consistent finite projection with neutral insertions preserves zero. This statement concerns the displayed moduli, including every invariant change of f and P that remains in the smooth patch. A term independent of both areas is outside the instanton test. The zero contribution leaves all 21 derivatives zero. It cannot select either of the two required normals. **UNRESOLVED** A nonperturbative continuum construction, additional sectors, accidental IR singularities, and the full physical vacuum.

## 2 · Where the missing term lives

**VERIFIED algebra.** In arbitrary nonnegative degree the two parameterized coordinate blocks compactify to projective spaces of dimensions 3a+2 and 3b+2. The restricted hypersurface gives 3d+1 equations of bidegree (3,3), leaving expected dimension three before fixing the domain. The three-point parameter count is consistent. For the X and Y hyperplanes the visible determinant has class 5dD−3(a,b), from d and 2d target sections and 3a,3b source sections. The hidden connecting determinant contributes 4dD from 2d columns of charge −D and 2d rows of charge D. Together these are exactly the canonical class plus the determinant of the equation bundle. This degree check alone does not prescribe FI insertions.

**VERIFIED in mixed degree.** The [sevenfold calculation](physics/audit.md) removes domain reparametrizations using the x projection. It retains 189 projective lines of maps for which all three y coordinates have a common zero. The graph prescription discards them. The numerator is globally holomorphic on the compact sevenfold. The total Koszul trace is zero, and the contribution supported on these basepoints is the negative of the one supported on graphs. The apparent double pole on the graph compactification is exactly the determinant-frame change. This statement about the algebraic trace does not require assigning 8262 individual inverse Jacobians.

**VERIFIED computation.** The [double-pole calculation](residue.md) now gives all three coefficients of the competing graph prescription. Both orientations agree across all four hidden triples, four slopes and two primes. For example in triple 012 at 10009 the graph polynomial at hidden slope 1 has coefficients (7982,8049,2448) in ascending shear power, up to the inherited overall sign. Its opposing supported contribution is (2027,1960,7561). These are finite-field representatives.

**REFUTED even as a rival two-field vacuum.** Under the specified graph prescription, after removing a common nonzero factor, W=A(z)+sL(z)+s²Q(z) for bundle shear s and hidden slope squared z. Its discriminant L²−4AQ is a square-free quartic in every construction. The equations W=∂ₛW=∂zW=0 would give a multiple root. This excludes supersymmetric Minkowski solutions even off the targeted shear value, with all remaining moduli at the inherited inputs. Extra interactions need not respect this exclusion.

## 3 · Four fields in compact geometry

**VERIFIED obstruction on the original bicubic.** For the visible monad and these hidden complexes all entries extend on the ambient product and their exactness on X is open. The hidden identity holds already on the product. Thus all invariant shapes lift in each sector locally. In particular the two Atiyah maps on these shapes vanish. At fixed shape the two bundle deformations are independent. The tree-level holomorphic Chern–Simons trace of a product of a visible and hidden generator vanishes for the direct sum of the two Lie algebras. The full family permits the shear moving both Δ and h. A hidden holomorphy requirement cannot force those visible values. This fails even before the R symmetry issue of LAW-0159.

**VERIFIED alternate construction.** [Geometry and proofs](geometry/README.md) use an extension of L⁻¹ by L with L=O(−1,−1,1,1) on a tetraquadric. An order-two free quotient and a different nonfree volume-odd involution commute on the base. The free action needs an E₇ center compensation in E₈ for the two-pair lift. The SU(2) bundle is stable on the cover at the displayed polarization, the descended gauge bundle is polystable and the ordinary Chern remainder is effective before adding a visible sector. On two odd invariant shape normals and two even bundle partners the obstruction matrix is
$$
T=\begin{pmatrix}-79/153&-19/9\\-53/153&-23/9\end{pmatrix},\qquad \det T=10/17 .
$$

**CONDITIONAL.** With the [Atiyah and holomorphic Chern–Simons interpretation](https://arxiv.org/abs/1107.5076), local fields x and b have leading superpotential bᵀTx. The crossed Hessian has determinant 100/289 in the displayed normalization. This realizes the charge pattern (2,2,0,0) modulo four. With all other fields consistently held fixed, the analytic implicit function theorem protects a nearby isolated critical point against sufficiently small R-preserving perturbations. Uniqueness makes it invariant, forcing x=0 and W=0. The determinant does not supply physical masses.

**VERIFIED counterexample to extrapolation.** On the quotient take the matrix M in [deck.log](geometry/deck.log), using zero-based standard basis vectors eⱼ. Its columns 3 and 5 vanish. Let η=a e₁+b e₃ and vary
$$
e=e_3+t e_5,\qquad M'=M+\eta(e_5^T-t e_3^T).
$$
Then M′e=0 exactly, although M′e₃=−tη. [Symbolic test](full.py) checks the deck action. The original obstruction projection of −tη is nonzero for tη≠0 since T is invertible. Along a=b=t small the old two coefficients drift at second order while the new extension stays holomorphic. Smoothness, freeness and slope stability persist locally. This path leaves the nonfree R-fixed subspace. It challenges holomorphy alone, without disproving selection in an R-invariant vacuum.

**UNRESOLVED unification gate.** The two normals in this example are geometric shape directions. No identification with the observed Higgs pair or the proton tensor has been made. The cyclic order-two deck group cannot support the previous independent order-three Wilson weights. The visible spectrum, full gauge anomaly conditions, moduli stabilization, soft breaking and rates remain mandatory tests. [Review, replay and Agent B handoff](review.md).
