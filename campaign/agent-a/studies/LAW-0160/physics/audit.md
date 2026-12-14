# Independent physical audit · a smaller rotation and the omitted boundary

**VERIFIED scope.** The [design](forecast.md) used the LAW-0159 field content and its open question. I developed a second auxiliary symmetry before seeing the new scores. The [boundary design](boundary-design.md) followed the symmetry derivation. [Code](audit.py) and [log](audit.log) use only SymPy and Z3. The earlier exclusion of intersecting axis lines is an inherited input. I have not evaluated the full string functional integral or repeated the 1,701-point trace.

## Keep the entire hidden sector turned on

**VERIFIED setup.** Let X and Y denote coordinate multiplets of charges x=(1,0) and y=(0,1), D=x+y. For the two visible constraints take chiral p₁,p₂ of charges −D,−2D. The hypersurface Fermi Λ has charge −3D. All three have R=1. The visible middle Fermis Γ have charges x,y and R=0. Use two ordinary hidden p and two ordinary charged Σ chirals with gauge charge −D and R=1, and six neutral middle Fermis with R=0. The latter have E=ΩβᵀΣ and J=βᵀp. Since βΩβᵀ=0, E·J=0. All other E are zero. The spectator S of charge +4D and R=1 is paired by a nonzero mass with Ξ of charge −4D and R=0. The chiral charges sum to zero in each gauge direction. [Direct sums](audit.py) check the quadratic gauge and mixed gauge–R, gauge–L and two auxiliary charge anomalies, with the R charge of a chiral fermion shifted down by one. There is no fermionic gauge redundancy in this assignment.

**VERIFIED rotation.** Assign charge +1 under C only to p₁,p₂ and Λ. The ordinary mixed gauge anomaly vanishes since −D−2D=−3D. This choice leaves both hidden interactions, both complex conjugates, all kinetic terms, and the spectator mass invariant. It suffices to scale the visible superpotential

$$
u\left[\Lambda P(X,Y)+\sum_i\Gamma_i\big(p_1 f_{1i}+p_2 f_{2i}\big)\right]
$$

by one common complex number u. The expression in brackets has charge +1. Scaling preserves E·J=0 identically, including at u=0. This avoids having to deform any hidden E coupling. The symmetry here is used for the twisted measure. It need not act on the four-dimensional vacuum.

**VERIFIED twisted index.** Use the genus-zero conventions of [Bertolini and Plesser, §§3–4 and appendix B](https://arxiv.org/pdf/1410.4541). Write d=a+b for gauge flux (a,b) in the nonnegative quadrant. The two charged right-moving fermions have respectively d and 2d unbarred zero modes, from the degree d−1 and 2d−1 bundles in the conjugate worldsheet convention. The left-moving Λ has 3d+1 barred zero modes, from degree 3d. Thus the Grassmann measure has charge

$$
-d-2d+(3d+1)=1.
$$

The gaugino insertions representing derivatives with respect to the two FI parameters are C-neutral. Ordinary bosonic variables and complex conjugates have cancelling Jacobians. The integer index holds in each ruling and the mixed cone. The excess one comes from curvature of the twisted worldsheet. It survives the zero mixed gauge anomaly.

**VERIFIED independent check.** Alternatively take C′=1 on coordinates and visible middle Fermis, +2 on hidden p, −2 on charged Σ, zero elsewhere. Then hidden E is invariant and hidden J has charge four. The hidden right-moving indices cancel in pairs. The measure charge is 3(a+1)+3(b+1)−3d=6. Holomorphic vertices have charges 2,4 for the visible block, 4 for hidden J and 6 for P. This reproduces the obstruction while keeping E fixed. The first rotation requires fewer deformations.

## Why the origin in u matters

**VERIFIED bosonic zero modes.** The half twist gives the negative chirals spin bundle O(−1). All p and Σ have degrees −1−d or −1−2d. Even when the hidden or visible bundle maps drop rank off the threefold, no corresponding scalar sections are released. S alone has degree 4d−1, with 4d sections before its mass is imposed. Keep its supersymmetric mass on. The on-shell fixed-locus equation from the conjugate Fermi sets S=0. Even without that condition the bosonic zero modes have charges x,y,4D, and their moment levels bound all three norms. At a generic positive level away from the diagonal one can avoid the stabilizer of an S-only orbit. A negative spectator would create an algebraic recession ray only if it had sections, which it does not in this cone. The cone test and the degree test must be used together.

**VERIFIED compact zero-mode space in the geometric chamber.** With the mass on and positive moment levels the polynomial data at u=0 are bounded by the two D equations. Modulo the two phases the coordinate space is the product of projective spaces of dimensions 3a+2 and 3b+2 in the usual polynomial compactification. In particular common roots of component polynomials are retained. Further holomorphic fixed-locus conditions are closed. For a negative first flux every first-coordinate section vanishes, and with S=0 all remaining contributions to that moment map are nonpositive. This is incompatible with its positive level, including the finite-area shift proportional to minus that flux. The second axis works equally. No extension to other phases is assumed.

**CONDITIONAL vanishing theorem for this model.** Apply the ordinary half-twisted GLSM Ward identities as in [Beasley and Witten, §3.4 and following linear-model discussion](https://arxiv.org/pdf/hep-th/0304115) and [Bertolini and Plesser, §3](https://arxiv.org/pdf/1410.4541). Work with the unnormalized protected FI three-point function F at fixed flux. Off shell, the derivative of the anti-superpotential with respect to the conjugate of u is the integral of a conjugate fermionic bottom component acted on by the scalar supercharge, up to total derivatives. The transformations of the fields do not involve u at fixed E. For a supersymmetric regulator with no surface term the derivative drops out. The change of variables by phase λ gives

$$
F(u)=\lambda F(\lambda u).
$$

Hence a nonzero holomorphic answer on a punctured disk must be proportional to 1/u. The compact twisted zero-mode description above rules out a pole from these scalar directions. In the usual localized calculation, keeping smooth kinetic terms and unintegrated fermions, the remaining integral over a compact domain is regular at u=0. Additional fermionic zero modes are integrated by polynomial insertions. No inverse determinant from integrating out massless fermions may be assumed. Equivalently every holomorphic Taylor coefficient of order k≥0 has charge 1+k and vanishes. The solver includes the excluded Laurent alternative k=−1. Holomorphic continuation within the nonsingular component gives F=0. This applies as a functional identity in the visible maps, with no cutoff in curve degree or coupling order.

**CONDITIONAL physical transfer.** If the FI operators compute the usual third derivatives of the singlet superpotential, each nonzero bidegree has at least one nonzero cubic derivative multiplier. Its instanton coefficient is then zero. For the free quotient on the sphere the finite gauge bundle is trivial, invariant insertions lift to the cover, and the common finite-group normalization cannot change zero. This requires a consistent lift of the measure with no additional sectors carrying a relative phase. The calculation concerns the displayed ordinary charged chiral UV realization. It does not prove the UV-to-IR dictionary including both gauge factors, the absence of accidental singularities, or a continuum definition of the functional measure. A rival must explain a pole, an anomalous Ward identity beyond this index, a different UV completion, or failure of the dictionary. Merely changing relative curve weights is insufficient.

## A concrete source of the graph discrepancy

**VERIFIED geometric comparison.** In degree (1,1), use an x-dominant compactification of polynomials modulo reparametrization. The first map has rank two and identifies the domain line with a line in the first plane. Allow the second linear map to have rank one. Write S for the tautological plane on the dual x-plane and W for the three-dimensional y coordinate space. The resulting smooth projective sevenfold is

$$
M_0=\mathbb P(S^*\otimes W).
$$

Take projectivization of lines, with relative hyperplane ξ and base class α=c₁(S*). The second map has coefficient line ξ. The incidence bundle E₀ is Sym⁶ S* twisted by 3ξ. Using additive notation for determinant classes yields

| Object | Derivation | Class |
|---|---|---|
| K₀ | base canonical, inverse determinant of S*⊗W and relative degree −6 | −6α−6ξ |
| det E₀ | weights 0 through 6, seven twists | 21α+21ξ |
| visible factor | targets S*(ξ), Sym³ S*(2ξ), subtract three y source twists | 7α+7ξ |
| hidden factor | twice the difference between S*(ξ) and S⊗det S(−ξ) by relative duality | 8α+8ξ |

**VERIFIED.** The hidden factor is the connecting determinant of a polynomial complex even when the second map drops rank. The middle term consists of six copies of O(−1) along the domain and is acyclic. The two determinants multiply to a global numerator in K₀ det E₀. If y has rank one, it equals a point Y times a linear form ℓ on the domain. The sextic is ℓ³P(x,Y), vanishing identically precisely for an x-axis solution and any [ℓ]. Thus the section has 189 additional projective lines in its zero support, with possible scheme structure. Each represents a family of basepoints, not a family of smooth mixed curves.

**VERIFIED blow-up.** Remember the target plane T of the second map. The graph of the two-by-two minors resolves the rank-one locus by blowing up its ideal. In a patch with a unit entry, row and column operations leave a two-entry column determining those minors and the remembered direction is their ratio. In the LAW-0159 bilinear graph notation β=c₁(T*), γ the graph hyperplane, one has ξ=β+γ from T*≅T⊗det T*. The exceptional divisor R has class α+β+2γ. In local coordinates take the second map equal to (u,zv) with z cutting out R. The graph equation is u y₁=z v y₀. Restriction of bidegree (k,k) to a raw binary form has diagonal orders max(0,j−k) for j=0,…,2k, by choosing the representative with least y₁ exponent for each v power. For k=3 the total order is six. For the visible targets k=1,2 the total is four before the y-source frame change. The three y source sections each change frame by z, giving net order **one**. The hidden factor gains order two. Indeed for a pair of restricted quadratics with shared factor u at z=0 the connecting matrix is their Bézoutian, obtained by dividing the antisymmetric product at two arguments by their bracket. At z=0 only the upper left entry can survive. With two row directions the full matrix has rank at most two there. The determinant therefore vanishes to order at least two, with the determinant-line comparison fixing the frame power independently of any extra zeros.

**VERIFIED divisor comparison.** The raw and graph complexes identify canonically on the rank-two open set. A difference of frames is supported on R, so its exponent follows from the class difference. Pullbacks from M₀ relative to the graph lines give −R for the canonical class, +6R for det E, +R for the visible factor and +2R for the hidden one. Consequently the ratio acquires precisely the frame exponent 1+2−(−1+6)=−2. This reproduces the apparent double pole by a change of compactification.

**VERIFIED algebraic cancellation.** By LAW-0159’s exclusion of intersecting axis lines, the compact graph zero locus misses R. Its proper image in M₀ is disjoint from the basepoint support. For the global numerator use the Koszul complex of E₀ twisted by K₀ det E₀. The section lifts to its final degree-zero term globally. Its image under projection to K₀ in degree −7 is therefore zero, including after the Serre trace. The complex is exact away from its zero support. Hypercohomology with support splits over the two disjoint closed pieces, so their localized traces are opposite. For finite simple graph zeros the graph trace is the ordinary inverse-Jacobian sum in compatible frames. For a general zero locus use the supported complex. Vanishing of a raw numerator along a positive-dimensional component does not imply a zero localized trace there.

**CONDITIONAL interpretation.** This is an algebraic model exhibiting exactly the missing boundary mechanism. Identifying its reparametrization quotient and trace with a particular gauge-fixed string integral requires a measure derivation. The Ward test uses the parameterized GLSM directly and does not require that identification. A graph-only nonzero result is compatible with a zero complete trace.
