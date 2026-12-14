# LAW-0151 · Can the unwanted pairs become heavy?

**VERIFIED in the tested models · 2026-12-14.** The balanced neutral family leaves ten extra pairs. The historical two-condensate alignments admit formal branches on which all eight extra Q and up pairs survive. In a separate three-family line-bundle example, a shape deformation missed by the polynomial presentation lifts both Higgs pairs at once. That model also lacks full quark ranks. None of these mechanisms supplies the requested spectrum.

**UNRESOLVED.** No general exclusion of the Tian–Yau neighborhood, all line bundles or all classical vacua follows. No measured signal or new fundamental law is claimed. The objective is a unified theory. Time remains a secondary diagnostic and the manuscript is on hold.

[Issue 329](https://github.com/prabhatg/no-time-physics/issues/329) · [Parent PR 336](https://github.com/prabhatg/no-time-physics/pull/336) at ad5b1798 · [Frozen test](protocol.md) · [Line-bundle derivation](benchmark.md) · [Adversarial review and Agent B handoff](review.md)

![Pair counts remaining on the individual branches and finite jets](spectrum.svg)

## 1. Unbroken trinification

**VERIFIED.** Use geometric characters $(0,2,1)$ for $(L,Q,Q^c)$. The Wilson action on $Q=(3,\bar3,1)$ has exponent one, so the geometric exponent must be two. Start with $(9,7,7)$ inputs and $(6,4,4)$ conjugates. A lift removes one of each and preserves the index three. In the table, $n:r$ denotes order $n$ with $r$ new independent pivots after taking earlier kernels and cokernels. Bare triples denote the three sectors at a common order.

| Status and domain | New lifts | Remaining pairs | Protection or limitation |
|---|---|---|---|
| VERIFIED 0111 internal shifts only, strict | none | 6,4,4 | Zero transferred map |
| VERIFIED 0111 strict maximal rays, either orientation | first (2,1,1) | 4,3,3 | Directed arrows and vanishing cross terms |
| VERIFIED 1110 axis 22, restricted formal | first (1,0,2) | 5,4,2 | Closed columns and phase symmetry |
| VERIFIED 1110 exchanged | first (1,2,0) | 5,2,4 | Exchanged restriction |
| VERIFIED 0111 axis 24 and exchange | first (1,1,1) | 5,3,3 | Same restriction, balanced |
| VERIFIED 0111 zero closed additions through cubic | L 1:1, 2:1 and colored 1:2 each | 4,2,2 | Finite jet |
| VERIFIED 0111 repaired through cubic | L 1:1, 2:2, 3:1 and colored 1:2 each | 2,2,2 | Finite jet |
| VERIFIED parent moving witness, leading data only | first (3,2,2) | 3,2,2 at first order | Later masses unresolved, reciprocal stationarity conditional |

**VERIFIED.** [Alternate transfer](strict/README.md) reverses the charged contraction and changes the vertex priority. Full block ranks over the rational regular representation of $\theta^3=2$ give the increments above. At order three the repaired column yields $3\theta$ in a direction independent of previous images. Without closed additions it yields zero. This is a check of the disputed pivot. It does not extend the jet. The earlier LAW-0148 mixed result concerns **ordinary series, this tangent, fixed 0111, classical**.

**VERIFIED.** For the strict equation the entire raw square vanishes in the chosen 26-dimensional span. The [support reduction](strict/results.log) and the transfer on all 64 charged columns bound the colored ranks by one each and L by two on *any* such formal path. Both orientations attain the bound. For arbitrary paths the L orders are the minimum entry valuation and the complementary determinant valuation whenever the determinant is nonzero. One colored order is shared by the two sectors. A late pivot changes the threshold without removing the ten-pair floor.

**VERIFIED.** [Recomputed axes](axes/axes.log) use the [earlier restricted algebra](https://github.com/prabhatg/no-time-physics/blob/ad5b1798505019c4f1cfe180f4cf79ac076cd2d1/campaign/agent-a/studies/LAW-0147/audit/branches/axes.md). The restricted fixed dimensions are $(20,74,57,5)$ and outgoing ranks $(20,52,5,0)$, so $H^2=0$. The residual at each successive order is closed by associativity. Primitives stay inside because the excluded Euler-to-cubic arrow cannot compose, while contraction preserves vertices and removes only Koszul bits. In particular **no correction has source 10**. For any closed x-cubic representative $p$ with target 10, $A_n p=0$ identically at every order. Its constant lift stays closed. On 1110, weights alone allow $(2,2,2)$. Removing the six slots with these protected columns leaves three distinct pivots with coefficients $1,-1,-1$. Interchanging factors inverts the deck generator and swaps Q with Qc. This uses the symmetry of the geometry and transports the restriction too.

## 2. Breaking by charged fields at fixed 0111

**VERIFIED within the [block calculation](charged/README.md).** Allow arbitrary leading SM-singlet L and conjugate C flavors in the occupied plane, zero first-order neutral deformation and arbitrary neutral repairs at order two. The neutral quadratic equations forbid 8 of 54 individual mesons. Even after repairs, the induced quartic superpotential and charged cubic equations force both colored spectator ranks to be at most three at order two. These maps are $4\times7$. All their nonzero entries and 783 unit-product tests are in [the log](charged/run.log).

| Status and flavor pairs | Neutral additions at second order | Q, up left | Scope |
|---|---|---|---|
| VERIFIED (14,7),(21,13) | none beyond primitives | 4,4 | Constructed formal branch |
| VERIFIED (0,8),(3,2) | none beyond primitives | 4,4 | Constructed formal branch |
| VERIFIED (10,13),(0,8) | 16,24 both one | 1,1 | Sharp through order two, charged F through three |
| REFUTED (10,13),(17,7) | 24,25 both one | apparent 0,0 | F fails at three |

**VERIFIED.** The all-order examples use two commuting surface restrictions and the absence of degree-two spectator classes in the resulting module. They are existence results. Holding the same leading fields and changing higher data need not preserve that protection.

**CONDITIONAL.** The regular $SU(5)$ structure block and the Wilson embedding identify the two spectator sectors. The two independent directions leave the Standard Model Lie algebra. No colored Goldstone is removed. The corrected leading D moments can be solved for any positive constant flavor metrics by a complex gauge transformation, as shown in the [derivation](charged/README.md). Analytic higher moments require regularity and no additional FI source. Three net families have zero color cubic and mixed gauge anomalies. In units of $6Y$, the family charges $1,-4,2,-3,6$ cancel the linear and cubic traces with multiplicities $6,3,3,2,1$. The weak doublet count is even. The vectorlike spectators cancel in pairs. These checks do not prove the Bianchi identity in a full vacuum.

## 3. An independent three-family benchmark

**VERIFIED.** [Detailed calculation](benchmark.md) for CICY {6732, 2, 1} reconstructs the full Wilson spectrum, including 15 invariant bundle directions. The nonpolynomial shape parameter $\lambda$ gives a Higgs matrix $\lambda C$ with $C$ invertible locally. Thus zero or two pairs remain holomorphically massless. The charge bounds on up and down ranks are $(2,1)$ with Higgs VEVs and at most $(2,2)$ even allowing lepton doublet VEVs. Actual split cup products saturate the first bounds. Generic baryon and lepton couplings survive projection. **CONDITIONAL** A tree-level scalar exchange cannot be rotated away for all three leptons. There is no numerical decay prediction.

**VERIFIED.** [Topology](benchmark.log) and [consistency checks](conditions.log) give a cover index $-6$, quotient index $-3$, $c_2(TX)-c_2(V)=(12,12,12,12,24)$ in the displayed pairings. With Chern matrix $V$ the mixed anomaly vector obeys $A=(1,1,3,5,5)=3{\bf1}+V^T(0,0,0,0,2)^T$. This checks the required Green–Schwarz direction. Modulo the common diagonal the axion matrix leaves $X=(-4,6,-4,1,1)$ massless at the split point. Including the singlets, both cubic and gravitational X traces vanish.

**CONDITIONAL.** With only the visible slope moment and small corrections in the axion image, the three independent slope coordinates can adjust locally. At the positive zero $(4,4,9,1,4)$ the unnormalized minor is 215040. Multiplying slopes by a smooth positive volume factor preserves rank there. The remaining X moment can balance $S_{42},S_{43}$ with charges $-5,+5$ at equal metric-normalized squared norms. This Higgses the continuous extra generator. The filtered construction solves the bundle integrability equations, and these one-way arrows alone cannot enter a pure singlet invariant without other arrows. Full shape and dilaton dynamics, hidden bundle or five-brane completion and corrected stability remain unresolved. Even granting every moment solution, the quark ranks fail.

## 4. Thresholds

**CONDITIONAL.** Let $M_*$ set the heavy mass unit and $\epsilon=v/M_*$ in dimension-one field units. Restore a common supergravity factor $f$ if applicable. For left and right positive kinetic metrics, take singular values of
$$
M_{\rm phys}=M_* f (Z_L^{-1/2})^T M_{\rm hol}(\epsilon)Z_R^{-1/2}.
$$
Smooth uniformly invertible kinetic matrices preserve rank and asymptotic orders. A nonzero order $n$ gives $m_i/M_*=c_i|\epsilon|^n(1+o(1))$ with $c_i>0$ from the normalized map on the surviving spaces. The charged order-two entries scale as $v^2/M_*$. For a required lower threshold $H_i$ the leading lower amplitude is $(H_i/(M_* c_i))^{1/n_i}$. For an upper limit $L_j$ the corresponding upper amplitude is $(L_j/(M_* c_j))^{1/n_j}$. Intersect all intervals with the small-deformation regime. A protected zero makes any strictly positive lower requirement impossible. **No common decoupling window exists on the displayed protected branches.** Finite jets alone do not decide a window.

**CONDITIONAL.** In C,L,R order the one-loop supersymmetric coefficients are $3(q+r,l+q,l+r)$ from bifundamental multiplicities after cancellation of the three families against the gauge terms. The alternative $3(q+r,l+r,l+q)$ lists C,R,L. Balanced strict saturation gives $(18,21,21)$, the 1110 axis gives $(18,27,21)$, and the exchange gives $(18,21,27)$. Below charged breaking with MSSM color content plus the pairs, $b_3=-3+2p_Q+p_u+p_d\ge9$ on the two displayed branches. In a constant-spectrum window, requiring $\alpha^{-1}(\Lambda)>1$ for $b>0$ gives $\Lambda/\mu<\exp[2\pi(\alpha^{-1}(\mu)-1)/b]$. This convention uses $d\alpha^{-1}/d\ln\mu=-b/(2\pi)$. No coupling, absolute scale or transition region was fitted.

**CONDITIONAL.** For the Higgs block the physical heavy/light ratio is bounded by $\kappa_2(C)\sqrt{\kappa_2(Z_L)\kappa_2(Z_R)}$. A desired larger gap cannot arise from tuning $\lambda$ alone. A metric with eigenvalues $1,10^{12}$ on one side and identity elsewhere permits a millionfold split even for $C=I$. A separate rank-one mass perturbation also escapes the holomorphic result. No metric hierarchy bound was derived. Equal orders never by themselves force equal masses.

## Reproduce

**VERIFIED environment.** Use Python 3.12.16, SymPy 1.14.0, z3-solver 4.15.4, Lean 4.19.0, GNU C++ 14.2 in C++17 mode, Bash and coreutils. From the extracted LAW-0151 directory run **bash replay.sh**. All cochain inputs are included. The script checks the manifest and reruns the arithmetic, alternate ranks, charged transfer, Lean, Z3 and [figure](spectrum.svg). No network or prior output outside this archive is needed. See [review](review.md) for proof boundaries and next tests.
