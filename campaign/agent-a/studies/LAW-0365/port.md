# Detector audit · Does correcting the mean recover the particle?

[Before scoring](portplan.md) · [Independent calculation](port.py) · [Results](port.log) · [Earlier carrier construction](../LAW-0363/carrier.md)

I received the proposal to use independent count calibration and the earlier radiation result. No primary evaluator or scored cases were shared. The analytic meter below is a favorable substitute for the actual calibration stream. The receiver, time-bin controls and memory attacks probe different interpretations of the same mean.

## Four stations on one ray

Assume flat spatial sections, $a(t)=1+t$ in conformal coordinates, stations at $0,1/3,2/3,1$ and normalized launch and collection modes with standard geometric dilution and propagation phase removed. For endpoints with scales a,b the bare radiation law has
$$
 H^2=\frac{a^2 b^2}{\sum_{k=0}^4 6\binom4k a^{4-k}(b-a)^k/[(k+2)(k+3)]}.
$$
The denominator integrates the fourth power along the ray with weight $6u(1-u)$. This independent exact summation reproduces $H_{03}^2=140/201$ and
$$
 R=\frac{H_{02}H_{13}}{H_{03}H_{12}}=\sqrt{47426553/44182256}=1.036064604.
$$
An ideal corrected kernel gives R=1. The statistic uses coherent magnitudes from alternate launches. Intermediate stations remain transparent unless chosen for that run. Separable source and detector gains cancel. A separate receiver gain for each path can copy either result. As an exploratory worst-case check let each arm retain a relative error of magnitude at most e after calibration. Either model's predicted ratio broadens by a factor between $c^{-2}$ and $c^2$, $c=(1+e)/(1-e)$. Their bands are disjoint only for $e<\tanh[(\log R)/8]=.004428659$. A 1% per-arm guarantee alone is insufficient. The same criterion need not be sharp if the errors are correlated in a known way.

## Separate a reweighted record from a transmitting apparatus

Consider a coherent hidden-port dilation with transmitted coefficient H and orthogonal component of norm $\sqrt{1-H^2}$. A number-conserving receiver acting only on the transmitted port and vacuum ancillas cannot move the missing excitation back. For a single herald its unconditional click probability is at most $H^2$, even with perfect knowledge of H. Hence scale doubling leaves a minimum missing fraction $61/201$. At a fixed collection efficiency η the coherent projection predicts $140η/201$ versus η for phase-only transmission, which reduces the coherent mean through random phase while preserving each particle. This test counts every launch, including those with no detection. Classical reweighting of a measured amplitude changes neither rate. At fixed output efficiency, a calibrated blank pulse and number-sensitive receiver test added quanta.

Three different physical completions remain.

* A receiver accessing **both** coherent ports can apply the inverse rotation with first row $(H,\sqrt{1-H^2})$ for real, aligned amplitudes. It must capture, delay and recombine the orthogonal component within the observation gate. For a random phase the inverse instead requires a control correlated with the actual phase realization. Independent geometry counts do not supply that realization.
* A linear phase-insensitive boson amplifier on the visible mode uses $b=\sqrt G\,a+L$, with independently prepared noise satisfying $[L,L^\dagger]=1-G$. Positivity implies $\langle L^\dagger L\rangle\ge (G-1)_+$. At $G=1/H^2$ the vacuum output has at least $61/140$ quanta per mode. This is the usual [amplifier noise bound](https://doi.org/10.1103/PhysRevD.26.1817) expressed as normally ordered **output** number. A pump and an idler or equivalent reservoir must supply energy and compensate any conserved charge. The bound does not describe a phase-sensitive device restricted to one quadrature. It cannot be applied to a fermion by replacing the commutator.
* A different microscopic transport law can change the propagating state before loss occurs. The identity on normalized modes is itself passive. A retarded Green function with dimensionful source strength, changing support or distinct launch and collection modes need not obey any one-particle interpretation. A change in which events form a link requires an independent derivation of the transmitter and detector state.

For prescribed unitary color transport the overlap and survival bounds apply to each normalized input, if all hidden modes carry the matching representation and the receiver sums over the transported color. Absolute colored single-particle detection and a nuclear binding law do not follow. In the ideal passive example the hidden modes can carry the same local energy and charge. Transport energy in an expanding metric, switching, delay-line stabilization, redshift matching, reference beams and measurement work remain external.

## Finite count challenge

Give the observer a favorable independent $C\sim\mathrm{Poisson}(D/H^2)$, using a near-null interval volume proportional to the beta integral with endpoint norms and reference exposure D supplied. This takes the thin-ray limit and ignores tilt errors. Let $A=H\sqrt{C/D}$ be the net amplitude after scalar correction and keep C=0. Then $EA^2=1$ but $EA<1$ by strict concavity. A passive normalized output must satisfy $|A|\le1$ per conditional record. Requiring mean square one would force $|A|=1$ almost surely. In fact any fixed count-only multiplier m(C) matching $H m(C)=1$ exactly for two distinct H would have to assign two values to **each** nonnegative count by full support. The same argument works for any finite collection of conditionally independent Poisson bins with strictly positive means. It excludes exact recovery by that rule, without excluding consistency or an algorithm with extra informative records.

|D|Probability A exceeds one|Probability within 1% of one|Mean A|Mean clipped amplitude|Mean clipped power|
|---:|---:|---:|---:|---:|---:|
|10|.46736|0|.99100|.94209|.89448|
|100|.49682|.19770|.99913|.98289|.96670|
|1,000|.50050|.54800|.99991|.99469|.98947|
|10,000|.49826|.98339|.99999|.99833|.99667|

The clipped benchmark $\min(A,1)$ grants the true H and the ability to alter the **whole** interaction. A downstream passive receiver cannot implement it in general. Realizing the random power gain C/D after visible loss incurs at least $E(C/D-1)_+\ge 61/140$ added vacuum quanta on average. The numerical sum uses a recurrence around the Poisson mode and a survival check on discarded probability and normalized first moment. It does not simulate an individual finite causal set. A receiver may wait for counts, but a record assembled after the pulse cannot have corrected the propagation of that pulse.

## Time-resolved test on the same detector

Write $h(r)$ for H at scale ratio r. Use [the symmetric phase law of 0363](../LAW-0363/carrier.md), with $E\exp(i xX)=h(e^x)$. Keep a fixed comoving emitter and receiver separated by one unit. Launch windows start at $i/64$, $i=0,1,2,3$, and their arrivals lie one conformal unit later. Thus $r_i=1+64/(64+i)$ and $x_i=\log r_i$. Assume pulses shorter than their separation, stable mode matching including redshift, and a calibrated relative phase. Use a balanced early-late excitation in the first two windows with a delay and recombiner at the receiver. The two-port probability difference at zero imposed phase is the real coherence times η, assigning zero to silence.

* For a common random X across launches the normalized visibility is $h(r_0/r_1)=.9999761485$.
* For independent X per launch it is $h(r_0)h(r_1)=.6991598957$.

Both agree on every single-launch distribution. Keep the phase shared along every leg of a given launch. Vary the launch separation while preserving the corresponding single-bin controls to test the time range of shared memory. The delay and phase reference are instruments. This time-bin design does not derive duration or distance from order.

### Attack on the time-bin discriminator

Take four phase draws with common marginal law μ. Replace the independent joint law by
$$
 dP_\kappa=\left[1+\kappa\prod_{i=0}^3\sin(x_i X_i)\right]\prod_i d\mu(X_i),\qquad |\kappa|\le1.
$$
This is positive and normalized. Integrating out one variable annihilates the perturbation. Every single-, two- and three-launch control agrees exactly with reset phases, including any phase or energy measurement restricted to those launches. A source could prepare a common four-window hidden state in advance for the prescribed schedule. The mechanism adds a dependence rule and a coefficient. It needs no information from later detections.

Use an independent balanced reference arm in each of four single-excitation interferometers. Let $D_i=+1,-1,0$ for the two outputs and a miss. Conditional on phases use independent detectors with $E[D_i\mid X_i]=η\sin(x_i X_i)$ and no dark counts. For the fourfold product,
$$
 E\prod_i D_i=\kappa η^4\prod_i[1-h(r_i^2)]/2^4.
$$
At κ=1 this gives .002744910 at unit efficiency and .001800935 at η=.9 against zero. A phase offset $|e_i|\le e<\pi/2$ independent of X gives a reset background of magnitude at most $b=η^4\sin^4(e)\prod_i h(r_i)$. The κ=1 contribution is at least the ideal signal times $\cos^4(e)$. For worst-case gap g between hypotheses, a midpoint threshold and Hoeffding's bound on independent blocks give summed errors at most $2\exp(-N g^2/8)$. A 1% sum at η=.9 requires at most 13,068,682 complete four-launch blocks by this bound at zero drift, or 14,062,690 at 5°. These are sufficient budgets, without optimizing the test. Every block counts. Dark counts, jointly drifting efficiencies and phase errors correlated with X are outside the bound. Even this fourth-order test cannot rule out memory first appearing in larger blocks. No claim of measured phase noise or a unique microscopic completion follows.

## Direct attack on the pulse-coincidence prediction

This additional calculation is exploratory. I read [the primary design](protocol.md) after scoring the channel examples. I received no primary evaluations. Consider a single calibrated cell and a sequence of windows with independent raw Poisson counts of common mean λ, the same independent Poisson pilot K of mean λ, and $p=\min(1,m/(1+K))$. Supply one recorded arrival order within each window. Each event passes when its auxiliary uniform mark lies below p. The question is whether single-pulse calibration plus an intensity sweep guarantees the excess cross moment.

**Rank-paired tape.** Draw a private uniform sequence once before emissions. Use $U_j$ for arrival j in the first window and $1-U_j$ in the second. Every one-window law conditional on the pilot, even given the raw counts, is exactly as for fresh iid thinning at every λ. The same holds for each window's nested samples at different m. Only storage or a common random tape is added. Emission one never waits for the second raw count. A finite implementation may switch to fresh marks past a fixed rank. The launch ordering and window resets must be supplied. This construction can act at one timelike station without coordinating separated sites.

For a matched rank, the joint pass probability is $(2p-1)_+$, so the conditional covariance contribution is $-\min(p,1-p)^2$. Distinct ranks are independent given the pilot and raw counts. Since the expected number of shared ranks is $\sum_{j\ge1}P(\mathrm{Pois}(λ)\ge j)^2$, the normalized covariance becomes
$$
 \frac{\mathrm{Var}(p)}{(Ep)^2}
 -\frac{E[\min(p,1-p)^2]}{(λ Ep)^2}
 \sum_{j\ge1}P(\mathrm{Pois}(λ)\ge j)^2.
$$
At λ=8 and m=4 the first term is .12211744. The full result is .06114893. The response $R=1+E[(K-λ)p]/Ep$ is .08603982, giving $(1-R)^2/λ=.10441540$. The adversary falls below the bound while preserving the one-window laws and raw pulse independence. **It violates the independent-marks premise across windows.** The bound survives with the premise. The log checks the violation at five design points, summing through 499 for pilot and rank indices with negligible Poisson tails. Inspect joint retention of same-rank arrivals conditional on the recorded pilot or randomize the tape independently of the selector to test this rival. A rejected carrier can be routed to a separate port with the same charge and local energy. Discarding records is not a model of physical annihilation.

**A second rival passing every triple.** At each rank draw four uniforms with density $1+\kappa\prod_{i=1}^4(1-2u_i)$ for $|\kappa|\le1$, independently across ranks. Every three-window experiment agrees exactly with fresh marks, even retaining all nested thresholds, raw times and pilot values. For selected counts $Y_i$, the extra fourth cross moment relative to fresh marks, also the change in the connected cumulant, is
$$
 \Delta E[Y_1Y_2Y_3Y_4]=
 \kappa E\{[p(1-p)]^4\}
 \sum_{j\ge1}P(\mathrm{Pois}(λ)\ge j)^4 .
$$
Only tuples using one common rank can contribute. Each integration over $[0,p]$ of $1-2u$ gives $p(1-p)$. At λ=8, m=4, κ=1 this changes the raw product by .014736645 and the mean-normalized value by .000061121. With exact pilot and rank tags one can instead condition on all four raw events existing at that rank and K=7. The four-pass probability then rises from 1/16 to $1/16+1/256$. Report this conditional diagnostic alongside the unconditional result. Arbitrary-order shared memory remains admissible without a law generating independent marks. This is a test of the selector in addition to the optical phase test above.
