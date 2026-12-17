# Which clocks and ranges can the charges themselves support?

**Conditional.** The same quadratic polarization model supports a stationary comparison of two oscillators and an independent range estimate from equilibrium work. Neither requires a duration input to its decoder. The Hamiltonian still assumes an evolution parameter. The apparatus still supplies the contact graph, preparation and readout.

This internal operational reviewer received the common Hamiltonian, a suggestion to test differences between copies, and the request for a static ruler. No new evaluator code, correlations or scores were shared. The reviewer wrote both the [generator](experiment.py) and [blind reader](reader.py) here. They run separately with only anonymous shuffled inputs reaching the decoder. [Design](protocol.md) and [local hash](freeze.sha256). Every result is synthetic.

## Two exact modes even with one copy

Let F sum the corner charges at each common vertex. A real normalized pattern m with zero average on each face, $Fm=0$, $R^T Bm=0$ and $L_f m=\lambda m$ gives an uncoupled oscillator. Both its phase and occupation components are physical, since the pattern is orthogonal to the gauge shifts. In coordinates $(x,p)$ along m with $[x,p]=i$,
$$
 H_m=J\lambda(p^2+x^2/4),\qquad \ddot x=-(J\lambda)^2 x.
$$
Since $A=R^T B\theta/(4N)$, these modes do not radiate in the quadratic theory. They can be read by addressing the constituent rings. A link-only observer cannot see them.

* **First mode.** On a unit cube assign x-dependent values +1 and −1 at the two x ends of both xy faces. Reverse those values on the two xz faces. Every vertex sum vanishes. Each nonzero x-edge difference cancels against the neighboring face. Each face has $\lambda=2$.
* **Second mode.** On a complete periodic xy plane label every face's corners $+1,-1,+1,-1$ in cyclic order starting at that face's lower corner. Adjacent faces give opposite assignments on shared edges. Every vertex sum again vanishes. Here $\lambda=4$. This mode needs support on the entire plane. The first and second patterns may be placed on disjoint rings.
* For N copies, repeat each pattern identically then normalize. At N≥2 either pattern of corner values also works on just one square using opposite signs on a pair of copies. The [direct incidence check](experiment.log) tests N=1,2 on side eight, including the full Hamilton equations and the exact charge constraints for both coordinates.

## A stationary clock comparison

Use the two frequencies $2J,4J$. Prepare the equal superposition
$$
 (|2,0\rangle+e^{i\delta}|0,1\rangle)/\sqrt2
$$
with its off-diagonal terms multiplied by a controlled coherence V in the density matrix. The excitation energy is exactly $4J$ in either component. Dephasing preserves this energy. The two single-clock states are independent of V and δ. The clock uses orthonormal phase vectors with entries $e^{in\phi}/\sqrt3$ for levels n=0,1,2 and $\phi=0,2\pi/3,4\pi/3$. Target states are $(|0\rangle\pm|1\rangle)/\sqrt2$ on the second oscillator. Overlaps give
$$
 P(\phi)=1/3,\qquad P(+\mid \phi,\delta,V,\text{prepared})=(1+V\cos(2\phi+\delta))/2.
$$
The sign follows from conjugating the phase vector. The joint probability has denominator six. A π change of preparation phase reverses the perfect prediction at φ=0 without changing either marginal or either energy. Thus the known preparation correlation is essential.

**Operational limitation.** Individual phase measurements need references. A joint energy-conserving analyzer is possible in principle. Compress the six effects to the degenerate total-energy shell. They remain positive and sum to its identity. The isometry obtained by stacking their positive square roots and writing six orthogonal degenerate pointer labels stays in the shell and extends to a unitary there. This introduces an analyzer and an initially ready register. It permits a stationary relation even without an external common phase. The [reader](reader.py) predicts probabilities without the target column, but no apparatus here writes a forecast before a future target can influence it. This is joint readout, not an autonomous chronology. Supplies include the relative phase, state preparation, a measurement event and resets. The shell calculation presumes the proposed bosonic theory beyond infinitesimal coherent amplitudes. A four-state microscopic ring has no automatic oscillator ladder.

[All 27 conditional cells](clock.tsv). Each setting uses 49,152 preparations and three settings of δ per coherence. Ties choose +. All outputs are retained with no silence, revocation or unresolved records. Five common evolution parameters give the same exact matrix predictions within 1e−11. The maximum absolute sampling error is .005457 under .03. These are multinomial draws from the model, so agreement tests the implementation.

| V | Correct | Wrong | Mean squared probability error against the binary outcome |
|---|---:|---:|---:|
| 1 | 120625 | 26831 | .125318 |
| .5 | 97441 | 50015 | .218202 |
| 0 | 73531 | 73925 | .250000 |

**Matched rival.** With only marginal level data, mix product vectors $(|0\rangle+e^{ia}|2\rangle)(|0\rangle+e^{i(a+\delta)}|1\rangle)/2$ uniformly over five equally spaced a. The code checks that this reproduces the V=.5 phase law and both marginals. But half the preparations have the wrong total energy. The separable visibility ceiling of .5 follows because each local coherence magnitude is at most .5, so the joint off-diagonal is at most .25 by convexity. This bound assumes the level support and the specified quantum measurements. An unrestricted classical joint sampler can mimic the recorded probabilities. Distinguish the product rival with a total-energy reading. A fundamental common time parameter still survives the entire test. Simultaneously rescaling J and the inverse duration preserves every phase. A stationary state supplies neither an elapsed interval nor an arrow.

## A separate work ruler

For imposed weak charges $\rho=e(\delta_0-\delta_v)$, minimize $J n^T L_f n$ at $Fn=\rho$ with each ring neutral. The minimum occurs at $n=L_f^+F^T K^+\rho$, $K=F L_f^+ F^T$, with energy $J\rho^T K^+\rho$. The phase cost has independent minimum zero. A vertex Fourier wave on one face has corner values $(1,x,xy,y)$, $x=e^{ik_i}$, $y=e^{ik_j}$. In the normalized sign basis the three nonconstant modes have eigenvalues 2,2,4. With $d_i=|1-x|^2$ and $d_j=|1-y|^2$, the face contributes
$$
 \frac{d_i(4-d_j)+d_j(4-d_i)}{8}+\frac{d_i d_j}{16}.
$$
Thus the full symbol is $N[\sum d_i-3\sum_{i<j}d_i d_j/16]$. The bracket lies between $\sum d_i/4$ and $\sum d_i$, removing only the constant mode. A direct side-eight constrained reconstruction verifies the occupation energy and charge constraints. Let G denote the periodic inverse of that bracket with zero mean. Static work in units $Je^2/N$ is $E_v=2[G(0)-G(v)]$. The quadratic Fourier singularity gives the leading infinite-volume form $E_v\sim E_\infty-1/(2\pi|v|)$, with additive lattice corrections. No propagation times enter. Imposed sources, translational order, charge neutralization, supports and a work meter are inputs.

A single straight specimen has marked positions 8 and 16 in primal edges. The decoder receives only two work differences, not the test location or graph. Eliminating the additive constant and charge scale gives
$$
 \hat r=16/[1+(E_{16}-E_v)/(E_{16}-E_8)].
$$
The two marks therefore pass by construction. [All work differences are recoverable from the energy table](distance.tsv). The 12 held-out vectors of lengths 5 through 12 include symmetry-related observations. Calibration errors are shared. Maximum absolute relative errors at L=64,128,256 are .80336%, .16164%, .10692%. The leading inverse-volume extrapolation on the last two sizes gives .09913%, conditional on that finite-size law. No independent noise model or meter precision is inferred.

At L=256 the estimate for (4,4,2) is 5.99358 against 6. The nearest neighbor reads 1.12067 and (1,1,0) reads 1.31083 against √2. The continuum inversion fails at short spans. A Gram matrix with unit diagonal and xy cross entry 1/2 preserves both marks and every circuit operation if the metric has no other coupling. It gives squared lengths 52 and 20 for (4,±4,2) while both work readings coincide. A material comparator with its own independently specified coupling could test this rival. Equal electrical ranges alone do not fix the physical metric.

## B #392 follow-up · neutral markers and charged clock backreaction

[Additional design](tag.md) and [hash](tag.sha256) after the preceding results. [Evaluator](tag.py) · [phase decoder](decode.py) · [all 24 phases](tag.tsv) · [scores](tag.log). This is a separate running clock, not a claim that the stationary comparison establishes duration.

On side eight at N=1 choose four disjoint cubes whose lowest corners are $(x,y,0)$ for $x,y$ independently 0 or 3. Each contains the first charged-ring mode constructed above. Let $|i,k\rangle$ denote k quanta in cube i, all others empty. Prepare the uniform superposition of the four route labels i, each with state $(|i,1\rangle+|i,2\rangle)/\sqrt2$. These modes are built from moving charge, with zero net vertex charge. A gauge-neutral register advances once per launch. It counts preparations, not the unknown time between them. A second bit switches for i=4 regardless of k. This copies a route label into a dump register without changing the excitation energy, which averages $3J$ per launch. The controlled flip commutes with the Hamiltonian on this subspace. Continuous evolution leads to a relative factor $e^{-2iJt}$ between levels. The meter samples two quadratures on separate identically prepared ensembles at the same delay. There are 32,768 launches per quadrature at each phase.

With $\varphi=2Jt$, the conditional probabilities for the positive outputs are $(1+\cos\varphi)/2$ and $(1+\sin\varphi)/2$. The denominator is the packet count in that measurement and selected port. Both retained and dumped packets have this same phase law. A blind reader computes the phase modulo one cycle with atan2 from signed count contrasts. All packets, including dumps, are recorded in the audit. The retained-only version hides dumps from the reader. The circular RMS errors were .004027 radians for all packets and .004357 for retained ones. The worst absolute errors were .01125 and .01345 radians, both within .04. The columns are correlated because the second is a subset of the first. No missing records, revocations or zero-denominator blocks occurred.

* **Count bias.** The neutral counter saw 1,572,864 launches. The charged reporter kept 1,180,550 and dumped 392,314. The linear bias was −24.94265%. Applying the previous passive diamond law to the count ratio gives −6.92173%, versus $100[(3/4)^{1/4}-1]=-6.93951$ percent from the ideal rates. This recovers the old *estimator* bias, without identifying the cubic order with a flat random diamond. The actual oscillator frequency remains $2J$.
* **Backreaction test.** Before measuring either route, project the route state back onto its uniform input. Independent reporting loss with no route information returns probability one. An orthogonal fourth-route tag gives $(3/4)^2+(1/4)^2=5/8$. The same count statistics therefore permit distinguishable coherent evolutions. Undoing the tag first restores unity. These are exact probabilities on separate control preparations.
* **Limit.** The clock advances autonomously between interventions. The superposition of distinct excitation energies, launch synchronization, phase convention, common stopping condition, register access, coherent reversal and label erasure are supplied resources. A common start or an independent phase reference cannot simply be discarded. The register backreaction is on coherence and reported counts. It does not establish geometry changing with charge, a neutral material oscillator rate, or an absolute scale of time.

## Reproduction

Run bash replay.sh with parent dependencies. [Z3 checks](counter.py) comprise eight exclusions and four witnesses in real algebra. They verify the reduced scalar claims and explicit alternatives only. No kernel proof of quantization or continuum behavior is implied. The loading and measurement apparatus, finite nonlinear corrections and gravity remain open.
