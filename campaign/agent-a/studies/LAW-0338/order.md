# Does using the gravitational operator choose a matter measure?

[Agent B #717](https://github.com/prabhatg/no-time-physics/pull/717) suggested using the same interval coefficients for gravity and matter. In a two-rank order fix the first rank and give the second permutation uniform prior. Intervals contain k strictly interior events. With smearing ε=1/2 define the lower triangular retarded matrix by diagonal −1/2 and entries $f(k)/2$ in the strict past, where $f(k)=2^{-k}(1-2k+\binom{k}{2})$. Elsewhere the entries vanish. Then

$$
A=-4\,\mathbf 1^T R\mathbf 1=2n-2\sum_{i\prec j} f(k_{ij}),\qquad
M=(R+R^T)/2-\mu I .
$$

The mass shift μ=1/16 was fixed before scoring. The same operator supplies an action and several **inequivalent** prescriptions for fields.

* The retarded determinant is $(-1/2)^n$ by triangularity, even with phases on strict links. A mass shift changes only the common base. Retarded propagation can still distinguish geometries. A single real quadratic form removes the antisymmetric part.
* For S real Gaussian fields, a positive diagnostic is $|\det M|^{-S/2}$. M need not be positive definite, so one cannot infer this by integrating a real Gibbs density with stiffness M. The signed comparison integrates $\exp(i x^TMx/2-\delta x^Tx/2)$, δ positive. Diagonalization gives one factor $\sqrt{2\pi}(\delta-i\lambda)^{-1/2}$ per eigenvalue. On taking δ to zero for nonsingular M, the additional phase is $\pi S\,\mathrm{signature}(M)/4$. This requires a contour prescription. A coherent history amplitude does not give a positive population by itself.
* The cover graph uses a positive gradient energy with one pin per component. The pinned cofactor is the number T of spanning trees per connected component, by the incidence-minor expansion in [the mathematical review](review_math.md). This predicts $T^{-S/2}$ without interval smearing.

### Competing forecasts on matched records

The following ratios are first over second with two real fields. Action and prior cancel for the marked pair, conditioned on either permutation. Equal reweighting by isomorphism class is a separate prior. The last column is the relative phase for **one** real field at the primary mass. [Source](order.py) · [Exact determinants](order.log) · [Regulator controls](singular.log)

|Rank pair|Graph|Retarded|Symmetric magnitude|δ=1/2 magnitude|Phase|
|---|---:|---:|---:|---:|---:|
|025413 / 134052|1.5|1|1.05178|1.01623|0|
|410352 / 315024|1.25|1|1.41278|.96700|0|
|50476213 / 46072513|1.4375|1|1.31763|.97473|0|
|56104732 / 52607413|1.75|1|.47057|.92577|π/2|

Two corrections to the review matter here. Directed degree multisets differ for the **first** pair. Its second member has exactly zero unsmeared massless determinant. The last three pairs have matching directed degree multisets. For the fourth pair the unsmeared massless value .8 reproduces, but the transfer band [.72,.88] fails. Smearing alone changes it to .109375, the primary shift gives $1838533/3907035$, and μ=1/4 gives 1.27212. The two-field relative phase is π modulo 2π as forecast. For the unsmeared massless pair the signatures are −4 and −2, hence the coherent two-field amplitude ratio is −.8. It is −.47057 for the primary case. The [sweep](order.log) gives both signatures and singular flags, with positive and negative counts (n ± signature)/2 for nonsingular matrices. Finite imaginary damping gives a complex phase determined by the individual eigenvalues rather than signature alone. The third difference on the [junction](junction.md) changes from −.08920 in the pinned graph to +13.95375 in the symmetric magnitude at L=0. These tests discriminate proposed rules. No measured probabilities have selected one.

For independent Haar cycles with action weight $\exp(\cos\theta-1)$, each of b fundamental cycles supplies $e^{-1} I_0(1)$ for U(1), or $2e^{-1} I_1(1)$ for SU(2) by its sine-squared class density. Both suppress extra cycles, favoring trees at fixed other factors. Both cancel exactly inside each matched pair. A metric-dependent kinetic coefficient, a shared plaquette action or charged matter inside M could change this. The [noncommuting test](gauge.log) demonstrates the risk of relying only on pair spectra.

**Interference design.** Coherently control the two fourth-pair simulator evolutions with a qubit. Calibrate the incident amplitudes equally with matter bypassed, implement a common Gaussian input, and project the matter register back onto the same normalized reference while preserving the path. Check convergence as the Gaussian aperture grows. On successful erasure scan a reference phase φ. For one field the ideal plus-port probability is $[1+V\cos(\phi+\pi/2)]/2$, $V=2\sqrt r/(1+r)=.932946$, where r=.47057 is the squared amplitude ratio. Calibrate the phase convention with a duplicate arm. Decoherence or a surviving which-path record reduces visibility. Count projections, both output ports, losses and failed erasures per input. The broad-state limit can drive the success probability to zero. Unknown path phase can mimic the shift. This requires timed external gates and a phase reference. It would test the programmed amplitude, without demonstrating a superposition of physical spacetimes.

### What exhaustive enumeration misses

[Integer histogram](order_hist.dat) rows store n, scaled determinant, signature, nullity, multiplicity. Divide determinants by $2^{n\max(4,n)}$. Inversion and reversal of both ranks reduce enumeration without changing the symmetric spectrum. All roots are real, so sign variations of the characteristic polynomial and its reflection count positive and negative roots exactly, ignoring zero coefficients. Every size sums to n factorial. Among **409,113 permutations** through n=9 there are no primary zeros. The two-field magnitude-weighted mean phase at n=9 is approximately −.26075i. It is conditional on a uniform base, with no extra gravity bias. The [Z3 search](gates.py) groups exact connected determinants by interval and directed-degree data. Four events give UNSAT. The initial expectation of exclusion at five was wrong. [13402 and 14203](smt/matched5.model) already separate with scaled magnitudes 676000 and 690336. Six also gives SAT. These are searches over exhaustively generated finite tables.

### Exact obstruction, including connected orders

Take three consecutive antichain layers of sizes 9,3,9. Reverse each internally in the second rank. The vector +1,0,−1 constant on the layers is a zero mode. In an outer row the diagonal is −9/16 and each opposite entry equals $f(3)/4=-1/16$. In a middle row the two outer sums cancel. [Lean](Junction.lean) checks this integer matrix after scaling by 16, the kernel and the determinant. Incomparable padding gives a pole at **every n≥21**. Disjoint copies give at least $\lfloor n/21\rfloor$ independent zeros. For any nonnegative integer multiple μ of 1/64 a related family has layers $(32+64\mu,4,32+64\mu)$ because $f(4)/4=-1/64$.

[Additional prediction](extension-plan.md). Take r incomparable 21-event blocks and any isolated padding. Put one new common maximum above all events. The cover graph is now connected. In each old block the internal operator is unchanged. At the common maximum all block vectors contribute the same scalar by symmetry. Differences of block vectors are therefore exact zeros. This gives at least $\lfloor(n-1)/21\rfloor-1$ independent zeros for connected orders, with [exact tests](connected.log) through 127. The two target sizes 50 and 80 give nullities 1 and 2 in this construction.

Each specific permutation has positive prior and finite bare action. Consequently the undamped positive sum is infinite for every S>0 at these sizes. The ordinary Fresnel factor for any such history also diverges along its null directions. No prescription for canceling singular histories coherently has been derived. Missing them in a simulation cannot rescue the positive sum.

**A discontinuity in the regulator.** At fixed n and positive S the damped weight behaves as $\delta^{-S z/2}$ times a finite nonzero factor when nullity is z. Dividing the finite sum by its largest power shows that δ approaching zero selects exactly the maximal-nullity histories. The factor on that set depends on their nonzero eigenvalues and prior. Taking a large size first could give a different result. The [damped ensemble](ensemble.md) uses a fixed, substantial δ. It estimates neither limit.

**An alternative with no imaginary regulator.** At this smearing the massless symmetric matrix has dyadic rational entries. Multiply it by a large enough power of two. The characteristic polynomial is then monic integral, so any rational eigenvalue of the original matrix must be dyadic by the rational root theorem. A reduced denominator with an odd factor therefore avoids every exact finite-order pole. At μ=1/15 the fourth ratio becomes **.571879**, closer to the primary prediction than .925775. The connected witnesses inherit eigenvalues −1/240. This guarantees finite normalization at each fixed n, independent of sampling. It gives no size-uniform gap, no preferred physical mass and no control of the continuum. A mass sweep with exact treatment of resonant families is a stronger next test than choosing one convenient shift.
