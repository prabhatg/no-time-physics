# An independent hidden gauge test on the same bicubic

**VERIFIED scope.** [Forecast](protocol.md) and [exploratory D-flat test](branch.md) have separate local digests. The reviewer saw the earlier counts and the proposed mechanism. [Implementation](check.py) uses no earlier evaluator. [Results](check.log) are exact arithmetic and rational enclosures.

## Boundary source and matter

**VERIFIED.** Use [LAW-0159](https://github.com/prabhatg/no-time-physics/blob/70fc6b64479668b7be3f6cf1c16a956dbc9326a2/campaign/agent-a/studies/LAW-0159/mixed.md), triple 012, trivial hidden Wilson action and root embedding. Let x,y be the covering hyperplanes, D=x+y. In K theory the tangent, visible and hidden classes are
$$
3O(x)+3O(y)-2O-O(3D),\qquad 3O(x)+3O(y)-O(D)-O(2D),\qquad
6O-2O(D)-2O(-D).
$$
The latter is the ordinary class, before specifying characters. All have zero first Chern class. The second classes in the ordered monomials $x^2,xy,y^2$ are (3,9,3), (1,5,1), (2,4,2). Their pairings with x,y are (36,36), (18,18), (18,18). Indeed $[X]=3D$ in the ambient product. The two bundle classes differ by a nonzero ambient polynomial, but their difference pairs to zero with both generators. This spans the test by weak Lefschetz and Poincaré duality over the rationals. Pullback from the free quotient is injective over the rationals. The [prior integral and slope audit](https://github.com/prabhatg/no-time-physics/blob/70fc6b64479668b7be3f6cf1c16a956dbc9326a2/campaign/agent-a/studies/LAW-0159/physics/hidden-review.md) establishes stability at equal polarization and absence of degree-four torsion downstairs. The anomaly test is cohomological. It does not construct a corrected metric, local Bianchi solution or supersymmetry breaking.

**REFUTED for the topological term.** In the no-five-brane approximation of [Lukas, Ovrut and Waldram](https://arxiv.org/pdf/hep-th/9808101), §§3–4, and [the multi-modulus formula](https://arxiv.org/pdf/hep-th/9806051), Eq. 6.16, the visible and hidden linear Kähler sources are proportional to pairings of $c_2(V)-c_2(TX)/2$ and its negative. Both vanish identically. Neither sign of a nonzero opposite Kähler slope follows here. **UNRESOLVED** Massive determinants, finite matching and physical wavefunction contributions. Vanishing of these topological numbers says nothing about their derivatives.

**VERIFIED.** The hidden middle cohomology U has
$$
H^1(U)=H^0(O(D))^{\oplus2}/\operatorname{im}H^0(O^6)
$$
by vanishing of the first two cohomologies of O(−D) and of $H^1(O)$, and absence of a constant kernel. The nine forms $\sum_i\omega^{ri}x_i y_{i+d}$ are the Fourier basis of the regular representation. Six distinct nontrivial characters occur once in the denominator. Each of the two numerator rows carries one trivial character. The code tests image rank six and rank eight after adjoining both invariant columns at 10009 and 10039. Hence H¹ dimension 12 upstairs, two downstairs. These invariant columns persist throughout the smooth saturated monad patch with the prescribed multiplicities. Varying the ordinary monad parameters there does not generate a tree-level bilinear mass. A mass from other effects is **UNRESOLVED**. The 012 bundle tangent dimension two in [LAW-0161](https://github.com/prabhatg/no-time-physics/blob/74d7225440efb2e0b2f015a76741f60b36371ecc/campaign/agent-a/studies/LAW-0161/hidden.md) counts singlets separately.

## Exact gauge orbit, with two physical controls

**VERIFIED algebra.** Resolve the 240 E₈ roots by pairing with $u=e_7+e_8$. At grade zero the 126 roots orthogonal to u give E₇. Grade +1 has 56 weights after subtracting u/2, and grade −1 gives their partners in the SU(2) doublet. The two extreme roots are ±u. Thus two invariant cohomology modes give two chiral 56s, with no extra doubling. In the root-length-two convention the Dynkin index is one quarter of the sum of squared pairings with a long coroot. This gives 30,18,6,6 for the E₈ adjoint, E₇ adjoint, 56, and regular D₄ adjoint. The restriction uses index-one inclusions. For four-dimensional N=1 gauge theory the Wilsonian coefficient is $b=3T_{\rm adj}-\sum T_R=42$, consistent with [Cho, Eqs. 3.9–3.10](https://arxiv.org/pdf/hep-th/9712116). A pure E₇ computation with 54 would require removing both 56s.

**VERIFIED new D-flat witness.** On the grade-one basis use the simply laced lattice construction. In integer simple-root coordinates the bimultiplicative sign on a pair r,k has exponent
$$
\sum_i r_i k_i + \sum_{i>j} r_i k_j (\alpha_i,\alpha_j)\pmod{2}.
$$
Its diagonal sign on roots is −1 and interchanging arguments introduces $(-1)^{(r,k)}$. A step sends k to k+r with this sign if the pairing is −1 and to zero otherwise. Coordinates printed in the witness log are twice the original Euclidean grade-one roots. The script checks all 7,875 step commutators on all 56 weights. The compact normalization has opposite steps related by negative transpose. With canonical metric all root moments and Cartan moments of both displayed vectors vanish individually. The second was found by three unnormalized compact rotations of the first in the SU(2) factors commuting with D₄. The code checks the moments directly.

**VERIFIED.** The first four Euclidean coordinates support a D₄ root system whose generators annihilate both displayed vectors. Thus the joint orbit has dimension at most 133−28=105. The generator action on the two vectors has rank 105 over Q and at both primes, giving precisely that stabilizer algebra and seven uneaten chiral coordinates. All D₄-neutral variations in the two eight-dimensional weight subspaces are neutral under this stabilizer. Nine broken commuting generators act there, leaving 16−9=7 neutral modes, so no charged ones remain. Aligned identical vectors instead give rank 55. The algebra alone does not specify the global gauge group. **CONDITIONAL** This classical canonical D-flat test does not establish F-flatness, integrated bundle deformations, or the physical Kähler metric.

## Scale test without a fitted hidden mass

**CONDITIONAL.** Use $I=4\pi\,{\rm Re}\,f=25$ and $M=2\,10^{25}$ eV as common benchmark inputs. One-loop running gives $\Lambda_b=M\exp(-2\pi I/b)$. At a common mass m well above strong coupling, explicit lifting of both 56s would give $\Lambda_{54}^{54}=m^{12}\Lambda_{42}^{42}$. On a single-scale generic Higgs ray at V with $\Lambda_{42}\ll V\le M$, match onto pure D₄. Continuity of inverse couplings gives
$$
\Lambda_{\rm D4}^{18}=\Lambda_{42}^{42}/V^{24},\qquad
\partial\ln\Lambda_{\rm D4}=\frac{42\,\partial\ln M-2\pi\,\partial I-24\,\partial\ln V}{18}.
$$
Threshold splittings and finite direction-dependent factors are omitted. Thus the most suppressed D₄ scale in this test is obtained by matching directly at M. If pure gaugino condensation gives a rigid superpotential proportional to $\Lambda_{\rm D4}^3$, scaling V along a ray gives $W\propto V^{-4}$. Its radial derivative cannot vanish at finite nonzero V without additional contributions. The pure strong scale itself does not supply a positive vacuum energy.

| VERIFIED numerical test within this matching scheme | log₁₀(Λ/eV) | log₁₀(Λ⁴/ρ_DE) | I required to equate the fourth power to ρ_DE |
|---|---:|---:|---:|
| Two light 56s, E₇ crossover | 23.6768 | 105.3091 | 430.2203 |
| D₄ matched at M | 21.5111 | 96.6464 | 184.3801 |
| Pure E₇ matched at M | 24.0377 | 106.7529 | 553.1404 |

**VERIFIED arithmetic.** The log uses $\ln(10)=3\ln2+\ln(5/4)$, bounded positive atanh series, and Machin's formula with alternating remainders. The table uses $\rho_{\rm DE}=2.5\,10^{-11}$ eV⁴. **REFUTED** Equating the fourth power of the benchmark scale to that density even on the single-scale D₄ branch. **UNRESOLVED** A complete potential with dynamical matching, supersymmetry breaking, possible vacuum cancellations, and reheating.
