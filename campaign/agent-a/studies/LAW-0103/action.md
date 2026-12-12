# Why a common quantum of action can be forced

## Assumptions before the argument

Suppose an independent work ledger determines an energy observable H, in joules or a model energy ε. Suppose a continuous, reversible time translation of a finite quantum system has the form $U(t)=\exp(-itG)$, with Hermitian angular generator G. A common time parameter, linear quantum mechanics, tensor composition, the Pauli algebra, the Born rule and an independently identifiable energy are physical assumptions. Do not yet identify the generator with energy. For a closed system, invariance of the expectation of H for **all** initial states is equivalent to $[G,H]=0$ by differentiation and polarization. Invariance along one measured trajectory would be far weaker.

If the only allowed generators are $sH+cI$, then an energy difference produces a relative angular frequency $s\Delta E$ up to phase orientation. With positive frequency convention, $\hbar=1/s$ and $h=2\pi/s$. One calibration in radians determines all ratios. Neither the sign of time orientation nor a numerical value for s is fixed by commutation. Rescaling all energies and ℏ together leaves the experiment invariant. The [BIPM](https://www.bipm.org/en/measurement-units/si-defining-constants) fixes $h=6.62607015\times10^{-34}$ J s exactly in SI. The physical issue is agreement of independently realized, dimensionless ratios.

## Sufficient graph condition

Consider a finite simple connected graph with one spin per vertex,

$$H=\sum_i (x_i X_i+z_i Z_i)+\sum_{i<j} J_{ij} Z_iZ_j.$$

Both fields at every site and all edge weights are nonzero. Missing links have zero weight. Require that **every pair has some third vertex adjacent to exactly one member of the pair**. G can use any Hermitian term on at most two sites, including missing links and Y components. This is a body-order restriction. Geometric range need not be short.

**Claim.** Every such conserved G equals $sH+cI$. Here is a coefficient proof over the reals. Compare independent Pauli strings in $[H,G]/(2i)$.

1. Fix sites i,j and a distinguishing k joined only to i among the pair, exchanging names if necessary. A generator term transverse (X or Y) at both i and j produces a three-site output transverse at i,j and Z at k. Only the $J_{ik}$ bond can produce that output. The rotation $X\mapsto Y,\ Y\mapsto-X$ at i is invertible. Thus all doubly transverse coefficients vanish.
2. Write the remaining site coefficients as $a_i,b_i,c_i$ on X,Y,Z. Write transverse-longitudinal coefficients as $u_{ij},v_{ij}$ on $X_iZ_j,Y_iZ_j$ for ordered pairs, and symmetric $w_{ij}$ on $Z_iZ_j$. The single $Z_i$ row forces $x_i b_i=0$. The $X_iX_j$ row alone would not isolate u. Instead the $X_iY_j$ row forces $x_j u_{ij}=0$, because doubly transverse terms are already absent. The $X_i Z_j$ row then forces $z_i v_{ij}+J_{ij} b_i=0$. Hence b, u and v all vanish.
3. The single $Y_i$ row gives $z_i a_i=x_i c_i$. The $Y_i Z_j$ row gives $J_{ij}a_i=x_i w_{ij}$. Off the graph, $w_{ij}=0$. On each edge $a_i/x_i=w_{ij}/J_{ij}=a_j/x_j$. Connectivity propagates one value s. Identity is unrestricted. Conversely every $sH+cI$ commutes.

This condition is sufficient. Failure of the graph condition is inconclusive. Related prior work proves absence of local charges in [mixed-field chains](https://arxiv.org/abs/2307.16703) and [higher-dimensional Ising systems](https://arxiv.org/abs/2412.18903). Our question concerns an arbitrary interaction graph, a bound on body order and its interpretation as a calibration condition. No novelty priority is asserted.

## Independent exact calculation

[Rank code](rank.py) expands the commutator using Pauli multiplication on base-four strings. A candidate column is one Pauli word. Each output row has an integer coefficient after using 100H. Sparse elimination over 65537 and 1000003 independently finds rank 1769 on 1770 traceless columns. A nonzero minor modulo a prime is nonzero over the rationals and reals. The explicit H null vector supplies the opposite bound. [Pivots](pivots.csv) record one prime, deterministic row selection, column and pivot value. This is an exact rank argument conditional on the encoded matrix. A separate four-site construction multiplies dense complex matrices. [Logs](rank.log) contain both primes.

| Model | Traceless nullity | Independent conserved directions |
|---|---:|---|
| Twenty factors | 1 | H |
| Remove the only battery link | 2 | Battery energy and remainder |
| Exchange-symmetric XY variant in uniform Z field | 3 | H, total Z, traceless part of total Z squared |

These explicit directions make the modular upper bounds tight. For the 68 supplied coefficients, with perturbations measured as fractional weights, the smallest positive singular value of the normalized commutator map is .03069 and the largest .45665. That sensitivity does not apply to the full 1770-column search. A one-percent change of B alone gives normalized Hilbert–Schmidt norm .00234 of $[H,G]/(2i)$.

[Enumeration](atlas.py) starts with one vertex and extends each representative by every nonempty set of incident edges. Removing a suitable leaf of a spanning tree leaves a connected graph, so every connected case occurs. Canonical masks use all relabelings within degree and neighbor-degree signatures. From orders 3 through 7 there are 2, 6, 21, 112 and 853 connected unlabeled graphs, of which 0, 1, 5, 31 and 293 satisfy the condition. All 330 returned one direction at the integer fields tried. See [records](atlas.csv). The general coefficient proof does not depend on this finite enumeration.

## Counterexample at higher body order

Write P for projection onto an all-up environment excluding site A. Then $PHP=cI+uX_A+vZ_A$ on that two-dimensional subspace. Here c=3.83, u=.53 and v=.56. The calibrated angular splitting is $2\sqrt{u^2+v^2}=1.54207652$ in simulation units. This is the initial local generator, not the spectrum of an isolated sector over long times.

The rival $G=H+.01(H-cI)^2$ in normalized units commutes exactly. Its square term projects to identity times $u^2+v^2+\sum_{j\ne A} x_j^2$. The first two terms come from the in-subspace block, the others from orthogonal single environmental flips and returns. It matches the same initial clock without adjustment. It also contains disjoint pairs of ZZ bonds coupled directly, hence four-body and potentially long range terms. Its peak discrepancies on clock B and the far wave are .012256 and .014479, while mean energy drifts by less than $8\times10^{-13}$. A different test on nine sites preserves an exact spectral gap with $G=H+.03(H-E_0)(H-E_1)$, but changes the top-to-bottom gap by 33.47%.

A sector-dependent phase scale is therefore excluded **within this energy and generator class**. The derivation does not fix Hilbert space structure, force a unique time across disconnected sectors, or establish that nature forbids extra conserved charges. Approximate locality, gauge constraints, continua, fields with unbounded spectra and interacting gravitational quantum theory remain open.

## Historical recoil closure

Use the raw inputs in [CODATA 2022 Tables I and XXV](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) from Morel et al. and Parker et al. and the AMDC relative masses, rather than using adjusted values calculated with a shared h. [Numerical inputs](recoil.json) · [Arithmetic](audit.py) · [Output](audit.log).

Let q denote the recoil-inferred h/m in m²/s and A the relative atomic mass. A universal conversion with correct optical and mass calibration predicts $R=q_{\rm Rb} A_{\rm Rb}/(q_{\rm Cs} A_{\rm Cs})=1$. The leading relative variance is the sum of four squared relative standard errors minus $2(0.1032)u_{A,Rb}u_{A,Cs}$, where u denotes fractional uncertainty. Only the quoted mass correlation is included. Recoil errors are taken independent. The discrepancy is $-2.33104\pm .43425$ parts per billion, or −5.37 standard errors. Applying the CODATA 2.5 uncertainty expansion for D1–D6 gives −2.15. The raw screen flags disagreement. The expanded screen does not.

This is a known inconsistency in a historical input set. A fractional +2.33104 ppb shift of the rubidium recoil calibration alone could restore equality. A single ratio cannot separate that possibility from changes to propagation, photon momentum, atomic response or phase conversion. The experiment already uses quantum and optical assumptions to infer q. There is no evidence here that h varies with species.

## An extra principle that excludes the square rival

A diagnostic suggested by the result is the independence of disconnected systems. Suppose one posits a *single continuous scalar function* f of total energy as the phase law on arbitrarily tunable independent systems. Adding a completely disconnected spectator of energy y should leave every transition frequency unchanged. With an accessible zero reference this requires
$f(x+y)-f(y)=f(x)-f(0)$.
Subtracting the constant gives the additive equation. Integer repetition, division into equal steps and continuity then extend a common slope from rational to real arguments on the accessible half-line. This argument excludes nonlinear f, under the stated assumption that the same scalar function works on all compositions. It does not eliminate generators depending on extra charges, or two different conversion coefficients assigned independently to permanently disconnected species.

For the square rival with fixed center c, a spectator change δy changes a gap Δ by $2(.01)\delta y\,\Delta$ in normalized units. One unit of remote energy would change the frequency by 2% of the reference gap even without an energy exchange. Rechoosing c separately for every remote preparation would change the law under test. The remaining question is whether ordinary spatial locality in a constrained theory enforces this independence without assuming a scalar f or limiting body order.
