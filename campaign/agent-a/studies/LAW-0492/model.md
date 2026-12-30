# When does an interaction count have a physical upper limit?

## Keep three kinds of rate separate

Let $N$ be the number of microscopic changes in one preparation, $J$ their long-run mean per laboratory second, and $R$ the reference counter rate. The observer has arm settings, hold tags and two port populations. Neither dataset records $N$. Relabeling a trajectory by a monotone parameter preserves its order. Even a global rescaling changes $J$ and $R$ together without changing $J/R$.

* **Energy.** Over a duration T, depletion by at least $\epsilon>0$ from a resource of initial size E with replenishment power P gives $\epsilon\mathbb E N\le E+PT$. Count gross replenishment and reusable energy separately. A reversible collision can return all its energy. For a closed autonomous system with a fixed ground and time-independent Hamiltonian, [Margolus and Levitin](https://arxiv.org/abs/quant-ph/9710043) constrain successive orthogonalizations to at most $2(E-E_0)/(\pi\hbar)$ per second. This requires the appropriate total system and a physically accessible energy above its ground. Many infinitesimal rotations can take place before a single orthogonalization. Adding a rest energy offset to both levels buys nothing.
* **Momentum.** A unidirectional transfer of at least $q_0$ along a monitored direction gives $J\le F/q_0$. Otherwise for any large finite J choose $q=F/J$. Even nonzero transfers can be subdivided, and with opposite currents the net difference leaves the traffic free. In a free-particle Poisson model the centered kinetic energy increases as $J\mathbb E q^2/(2m)\ge F^2/(2mJ)$. A heating ceiling can therefore impose a **lower** rate. Trap dynamics and recovery must be modeled before applying it.
* **Information.** A unitary may preserve all initial information without exporting an independent message. A detector's own randomness need not describe an upstream event. A logically reversible counter modulo M has finite snapshot entropy even after many visits. [Landauer erasure](https://doi.org/10.1038/nature10872) concerns resetting a memory under specified thermal conditions. Energy conservation does not assign $k_BT\ln 2$ to every change. For a receiver that must decode a fresh message with entropy rate b nats per event, vanishing block error, no bypass and a communication capacity C in nats/s, $Jb\le C$. For correlated messages b must be the new information conditional on prior accessible records. If only a fraction is independently reported, charge that fraction. Finite memory postponed beyond the experiment and preshared resources change the accounting.

Adding unobserved identity updates to a stochastic description changes the nominal rate exactly without changing a single observable. Even the generator $J(U\rho U^\dagger-\rho)$ permits additional identity jumps. Thus a count must refer to a physical instrument or specified action, including failures and silence.

## Candidate dynamics

In a locally vertical coordinate x increasing downward, prepare a superposition with separation d. In the usual weak-field model $V=-Fx$, $F=mg$. In the candidate **remove this coherent force term** and let one interaction apply $U_q=\exp(iq\hat x/\hbar)$ with independent $q\ge0$. The translation is unitary and preserves probability. The source and support receive the balancing impulse. Use the laboratory trap and laser controls in both models. During the hold assume effectively fixed paths and no other hold-dependent phase after subtraction of calibrated controls. The ensemble law and path gain are

$$
\dot\rho=J(\mathbb E U_q\rho U_q^\dagger-\rho),\qquad
g(d)=J(\mathbb E e^{iqd/\hbar}-1)=-\Gamma+i\Omega,\qquad
F=J\mathbb E q .
$$

This is a completely positive Poisson mixture. Translation covariance follows because translating x produces a scalar phase on each kick. The equivalence of the gravitational and inertial masses and the direction of g are inputs. No relativistic field equation or microscopic interaction cross section follows.

**Order without a scheduler.** With probabilities proportional to J and R choose a kick or a reference increment, appending each record only after its predecessor. Conditional on the Nth reference increment, summing the intervening geometric counts gives $(1-g/R)^{-N}$. This construction uses the ratio alone. Independent timed Poisson streams realize the same sequence exactly. At a sharp hold T the gain is instead $\exp(gT)$, the large-R limit at fixed $N/R=T$. Neither the clock precision nor a physical entropy flux per second follows from the sequence. Random time gates, negative-binomial stopping and a sharp hold may give different data.

**Physical closure under test.** Suppose a single outward propagating, gapless bosonic mode family carries the records of a collimated flux perfectly reflected from a supported probe. No idle or additional outgoing power is available. For incoming energy E the transfer is $2E/c$, so the gross reflected power is $P=Fc/2$. This is zero net absorption in the ideal stationary limit. Recoil, a phase reference, the force on the support, illumination, sorting, dead time, storage and erasure all require real apparatus. A causal channel can deliver a message only after propagation. The stationary block bound permits delayed decoding. If reflected energy is depleted it is generous to use the ideal P for that geometry. A diffuse bath or counterpropagating flux could supply far more power at fixed F.

For K independent outward families at fixed total P, [Pendry's limit](https://doi.org/10.1088/0305-4470/16/10/012) gives, with natural logarithms,

$$
C\le\min_{\beta>0}\left[\beta P+\frac{K\pi}{12\hbar\beta}\right]
=\sqrt{\frac{K\pi P}{3\hbar}},\qquad
J\le B=\frac1b\sqrt{\frac{K\pi Fc}{6\hbar}}.
$$

The [record audit](record-audit.md) derives this from mode density and the Gibbs bound, including the unassisted decoding assumption and polarization count. The strong law fixes $K=1$ and $b=\ln 2$. Requiring faithful recovery of the occupancy of disjoint Poisson bins of length $\ln 2/J$ would demand J nats/s by itself. Those bins require a reference. Do not sum the two costs unless independent. Finite-time blocks, a free zero mode, arbitrarily many directions, external source records and multiple cooperating atoms need separate models. The hypothesized one-port coupling of the force to one atom is a restriction imposed for a falsifiable test. Its realization in nature is unknown.

## A necessary inequality with no small-kick expansion

Because a characteristic function lies in the closed unit disk,

$$
\Gamma^2+\Omega^2\le2J\Gamma,\qquad
\frac{\Gamma^2+\Omega^2}{2\Gamma}\le J\le B\quad(\Gamma>0).
$$

Zero loss requires zero mark phase rate. With $|\Omega|\ge W=\eta Fd/\hbar$, $W>B$ is impossible. Otherwise

$$
\Gamma\ge\frac{W^2}{B+\sqrt{B^2-W^2}},\qquad
\mathcal V(T)\le\mathcal V_0 e^{-\Gamma T},\qquad \mathcal V_0\le1 .
$$

This allows all phase wraps. At small $W/B$, the leading loss floor scales as $b\,\eta^2 d^2 F^{3/2}/\sqrt K$ times $\sqrt{6/(\pi c)}/(2\hbar^{3/2})$. Measure its force and spacing dependence independently. Increasing K by a factor of four halves the leading floor at the same gross power. The disk alone permits saturation even at a constrained impulse mean via wraps in the stated high-response regime. See [math audit](math-audit.md). A realizable entropy-carrying spectrum can be more restrictive. The [single-boson audit](record-audit.md) strengthens the leading necessary floor by at least a factor 1.23 using an additional spectral identification. This exploratory numerical quadrature is separate from the frozen comparison.

## Exact escapes and a prospective control

1. A coherent potential with dephasing from the trap carries the same force and frequency. Loss is an apparatus parameter. An impulse $h/d$ at rate $Fd/h$ gives the right force with zero phase and zero decoherence at d. Thus force by itself cannot justify the 90% response.
2. An ideal reflected coherent field at 1 MHz has the same gross power and force with $4.893\times10^{11}$ quanta/s. It communicates no fresh labels. At 3.9 μm its predicted loss is .00654/s with essentially full response. Further ordinary damping can match the Xu exponential. This illustrates a loophole, without assuming Cs is an ideal radio mirror.
3. Equally spaced kicks with a random initial offset have the same mean rate and force. Write $JT=n+u$, integer n and $0\le u<1$. With $\phi=Fd/(\hbar J)$ the exact gain is $e^{in\phi}(1-u+ue^{i\phi})$. The squared visibility is $1-4u(1-u)\sin^2(\phi/2)$ and fully revives every period. Even at the one-channel cap its worst visibility deficit for Xu is about $1.2\times10^{-10}$. This escape imports a regular clock and only matches the force and rate constraints. It supplies no construction of an efficient record code. On a controllable phase device tune $\phi=\pi/2$. At half a period it gives $1/\sqrt2$ versus $e^{-1/2}$ for Poisson kicks, and at one period 1 versus $e^{-1}$. Measure the waiting-time distribution and restore phase with the measured kicks as a control. A rate ceiling alone cannot replace a noise model.

## The next harmonic of LAW-0491

Use the same event stream on three coherences, with phasor X, $g_k=J(\mathbb E X^k-1)$, no coherent drift. Calibrate $g_1=r(i-1)$, $g_2=2g_1$, measure an independent cap $B=2.5r$, then hold out $g_3$. The [full moment proof](math-audit.md) gives

$$
|g_3/r+3-5i/3|\le2/3 .
$$

Thus the highest third angular rate is $7r/3$, with minimum complex miss $2r/3$ from the additive target. The older bound was about $.6202r$. An ordinary drift plus dephasing can give the additive target, as can an allowed jump law at $B=3r$. For example a mixture at rate $3r$ on the three cube roots of i with probabilities solving $\mathbb E X=(2+i)/3$ gives the first three target moments. 

Use a phase modulator addressing three number-state gaps or a common momentum pulse stream at d, 2d and 3d. Certify incident pulse flux above a calibrated per-pulse energy threshold, veto side paths, and use random hold settings with signed quadratures to unwrap local generators. Ensure one counted phase operation per pulse, audit control leakage and missing records, and repeat with the direction reversed. Avoid imputing the cap from the same loss fit. At $r=100$/s and $J\le250$/s the additive third frequency is 300 rad/s against a ceiling of 233.33 rad/s. With simultaneous complex errors at most $0.05r$ per reading and upper cap error $0.05r$, the error allowance $(2\sqrt{37}+12+18+32)0.05r=3.71r$ is below the witness gap $12r$. Include calibration uncertainty in r in that region. [Work.lean](Work.lean) checks this certificate's underlying square and implication. A modulator tests the mechanism in a controlled device. Neither deposited atom series measures this triple or a physical microscopic cap.
