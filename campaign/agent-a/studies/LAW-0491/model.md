# From interaction choices to a clock test

## The freedom left by the earlier laws

The masked junction and reuse tests in [0471](../LAW-0471/README.md), [0472](../LAW-0472/README.md), [0473](../LAW-0473/README.md), [0474](../LAW-0474/README.md) and [0475](../LAW-0475/README.md) concern correlations of localized input and output ports. [0480](../LAW-0480/README.md) found a phase-noise mimic. [0484](../LAW-0484/README.md) gives the memory alternative to location. [0485](../LAW-0485/README.md) and [0486](../LAW-0486/README.md) investigated a finite phase readout and a reusable reference. A completion flag can depend on interactions even when every accepted history implements the same operation, as in [0487](../LAW-0487/README.md) and [Agent B's replay](https://github.com/prabhatg/no-time-physics/pull/1037). [0488](../LAW-0488/README.md) and [0489](../LAW-0489/README.md) addressed conserved completion and relay. [0490](../LAW-0490/README.md) showed that a competition between labels can sense relative weights but leaves a common rate free. We retain that ambiguity and ask whether fluctuations of the competition degrade an observable phase. This is a targeted review of the indexed studies.

## Generative law

A preparation supplies two-level systems, a basis, a sign convention for phase, an excitation gap per system and allowed subsets of systems. A local event on an exact subset $S$ applies the diagonal phase $e^{i\theta n_j}$ to each member $j$, with excited-state projector $n_j$. The same angle applies to every member and every jump. Populations and the uncoupled energy distribution are unchanged. This says nothing about the energy or entropy cost of a controller that writes an irreversible record. We assume interactions used for preparation and analysis are off during the comparison.

At each choice use the normalized positive weights of the available operations and a reference mark. A reference count advances the stop register. A readout is enabled after $N$ marks. No duration is needed to generate the sequence. A choice consumes a predecessor and writes a successor. Ordering consecutive choices and providing fresh randomness are premises. Independent operations may commute. This construction has no derivation of the very first precedence relation or the thermodynamic arrow.

Let $p_S$ be the mark weights and $R$ the reference weight in a common arbitrary unit. An off-diagonal matrix element with occupation differences $d_j$ gains a factor per mark. Sum the first-step recursion, using the geometric series of non-reference marks. For $R>0$ and finite total weight,

$$
z_d=\sum_S p_S\left[\exp(i\theta\sum_{j\in S}d_j)-1\right],\qquad
F_N(d)=\left(\frac{R}{R-z_d}\right)^N .
$$

The reference fires almost surely. If the device ceases to reset or stops based on phase, this transform need not hold. Rescaling all weights leaves it invariant. Each marginal weight is set to $\omega_j/\sin\theta$ for measured angular frequency $\omega_j=2\pi\nu_j$ and $0<\theta\le\pi/2$. This convention calibrates the imaginary generator, not the unwrapped mean phase. Writing $\alpha=\tan(\theta/2)$ gives $z_j=-\alpha\omega_j+i\omega_j$. A supplied conversion $T=N/R$ gives $F_N\to e^{T z_d}$ at fixed $T$. Only frequency ratios belong to the bare event law. Seconds, $E=\hbar\omega=h\nu$ and the standards used to report them are inputs. The frozen four-phase choice is $\theta=\pi/2$, $\alpha=1$. The smooth limit requires diverging update activity at fixed nonzero frequency.

**Exact timed rival.** Give every allowed operation its own independent exponential waiting time with rate proportional to its weight. Integration over the first waiting time gives the specified winner probabilities. Restart after each choice, with any new weights determined by the recorded past. By induction every label history, conditional quantum operation and adaptive intervention at those boundaries agrees. The time of the Nth reference mark has a gamma law, giving exactly the same transform. An unrestricted observer who sees only those records cannot separate the two generative stories by any number of trials. A controller that measures elapsed time mid-step, or a bounded local resource, adds a premise. This result covers this race class. It is not a theorem about every quantum process.

## What event discreteness costs

The same first harmonic can be produced by many jump angles. Suppose all phase drift comes from independent memoryless jumps of total weight $J$, without continuous Hamiltonian drift. In units $r=J/\omega$, the mean of a unit phasor has modulus at most one. Hence

$$
(r-\alpha)^2+1\le r^2,\qquad
\frac{2\pi J}{\omega}\ge \pi\frac{1+\alpha^2}{\alpha}.
$$

One fixed angle attains equality. The left side counts expected marks per observed cycle in the timed embedding. It is invariant to choice of time unit. The optical independent branch requires at least $1.30\times10^{17}$ marks per cycle under the [optical assumptions](optical-audit.md). The exploratory neutral B bound instead gives 33.62 marks per cycle. For a unidirectional equal angular grid with step $2\pi/n$ it demands $n\ge34$. These are resource bounds on this class. Memory, deterministic drift, selective stopping or shared events can evade the corresponding inference. A mark need not dissipate a quantum of energy.

## Pair with unequal splittings

Take $s=f\min(\omega_A,\omega_B)$ in angular units. Assign weight $s/\sin\theta$ to a joint update and the remaining weights to private updates. The exchange and sum phases satisfy

$$
\begin{aligned}
\Gamma_- &=\alpha(\omega_A+\omega_B-2s), &\Omega_-&=\omega_A-\omega_B,\\
\Gamma_+ &=\Gamma_-+2s\sin\theta, &\Omega_+&=\omega_A+\omega_B-2s(1-\cos\theta).
\end{aligned}
$$

Here $\Gamma=-\mathrm{Re}\,z$ and $\Omega=\mathrm{Im}\,z$. Thus the sum-frequency deficit is $\alpha(\Gamma_+-\Gamma_-)$. The equality comes from the second harmonic of a shared kick. Requiring the second-harmonic generator to be twice the first for a single nonzero common step would require $(e^{i\theta}-1)^2=0$. Agreement of the two single-clock frequencies alone does not ensure additivity of the measured joint coherence.

At fixed mean, the predicted loss has a cusp proportional to $f|\omega_A-\omega_B|$. A joint echo flips the phase sign but leaves the damping. At finite N, include the known reference loss away from resonance. A common stream with local acceptance thresholds builds the same cusp in ordinary time, and even an analytic joint generator can exactly reproduce every point on any preannounced finite grid while preserving all intermediate single-clock channels. See the [construction and curvature test](math-audit.md). Only an independent bound on the rival's curvature or resources makes that experiment discriminating. A shared random stream requires a common cause and matched windows. No instantaneous message between spacelike settings is assumed.

## A stronger test after the first comparisons

Can arbitrary sharing protect all observables? The [three-system experiment](experiment.md) asks for an exchange at equal gaps and conversion of two low excitations to one high excitation. Both comparisons are internal to fixed-energy subspaces. Their loss must add to a positive minimum for every way of sharing fixed steps. Allowing two different step angles gives a timed process that evades the minimum and preserves every single-system calibration. The [finite ladder result](ladder.md) extends the escape to arbitrary finite harmonic calibrations.
