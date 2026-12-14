# LAW-0089 · Three clocks, separate launches and one junction

[Issue #253](https://github.com/prabhatg/no-time-physics/issues/253) · [First freeze](https://github.com/prabhatg/no-time-physics/commit/c9907b7eb336652708983f4eed8940155cffebc1) · [Second freeze](https://github.com/prabhatg/no-time-physics/commit/47cceea438495d69b0ab2a3ffdd9a85ec4e1e248) · [Replay](../../archives/LAW-0089-replay.zip) · [SHA-256](../../archives/LAW-0089-replay.sha256) · [Next source test](next.md)

**Which clock arrives first depends on how launch dynamics compare with transport.** We removed the shared phase window of [LAW-0088](../LAW-0088/README.md). Three independently released probes traversed different guides. Increasing all launch strengths together left every isolated integrated reading and all six launch-order probabilities unchanged. Yet the probability that a particular receiver clicked first moved by as much as **8.02 percentage points**.

One local comparison between a returning probe and a second launch recovered the missing ratio for a constant source. A fluctuating source defeated that comparison in all six matched challenges. This is a conditional result about information in synthetic records. The benchmark still supplies a common cause, local dynamics, quantum probabilities, a spatial network and Markov sinks. A calculation without timestamps and a calculation using time gave the same predictions when given equivalent dynamics. Neither establishes whether time is fundamental.

![The largest first-click changes exceed the two-point incompatibility threshold in all pairs](comparison.svg)

| Controlled comparison | Matched pairs | Largest component change per pair, percentage points | Pairs above 2 points |
| --- | ---: | ---: | ---: |
| Same separate records and source order | 8 | 6.61–8.02 | 8 |
| Also same internal comparison | 6 | 4.24–5.36 | 6 |

These are deterministic differences in probabilities. There are no laboratory trials or statistical significance estimates. A gap above two points means no common prediction is within one point of both targets.

## How the clocks meet

A local latch makes three separate loaded sources eligible. Each releases a balanced two-rail excitation after its own random delay. The probes have different charge, hopping, mass, loss and capture parameters. The two paths around a rhombus interfere. A phase on one link depends on charge and signed area. A persistent degenerate marker adds a phase on that link on every visit. Its two eigenstates are averaged only at readout. Both rail amplitudes reach the same local analyzer. Each probe has its own absorbing counter at the junction. All other exits are misses. No common flight interval, equal accumulated count or simultaneous arrival is supplied. The latch is still a shared starting condition.

Let fᵢ be the unconditional D-click density and Bᵢ its integral up to an arbitrary coordinate t. A competing loss leaves Bᵢ below one even at infinity. The probability of i first is

    ∫ fᵢ(t) [1−Bⱼ(t)] [1−Bₖ(t)] dt.

The missing probability is that all three probes fail. It is retained. The complex unnormalized fringe F is the integral of the signal amplitude times the conjugated reference amplitude weighted by capture strength. Its positive port is (hit + Re(zF))/2. Summing the three ordered signed correlations recovers the product of the three fringes. They are correlations of ordered records from conditionally independent probes. A classical stochastic wave model remains viable for these observables.

For example, in pair four the first-click probabilities W,V,T changed from (0.086247, 0.576181, 0.321861) to (0.132875, 0.495953, 0.355461). All-missed probability stayed about 0.01571. The signed ordered correlation changed by up to 0.02313 over the eight pairs. Six pairs exceeded 0.01 on that secondary test.

## What can be eliminated?

An isolated release density integrates to one. Convolving with it preserves integrated outputs. For independent exponential releases, the probability of launch order i,j,k is λᵢ/(Σλ) times λⱼ/(λⱼ+λₖ). Common rescaling cancels. Once a guide competes with a launch the cancellation can fail. Even a classical source with strengths 1 and 3, one link of strength 3 on the first path and immediate detection on the second changes its first probability from 1/8 to 1/12 when both source strengths double.

The [balance predictor](balance.py) decomposes each guide into decaying modes and algebraically eliminates intermediate populations. For density mode a, release strength λ contributes λ/(λ−a) multiplying the difference of the two decay modes. Integrating products replaces a triple of modes by the reciprocal of their sum. A common rescaling of **all** dynamics cancels. This construction needs coherent mode information, site connectivity and relative coupling strengths. It is a global solution of local equations, and it retains relative timing information. A physical event law that generates these numbers remains open.

The [timed evaluator](timed.py) independently propagates unlaunched populations, rail density matrices and accumulated clicks with matrix exponentials, then integrates products by composite Gauss–Legendre quadrature. A straight T traversal fixes phase per supplied charge and unit oriented area on the principal branch. This does not fix absolute action. The first enriched calculation uses a T launch against a known loss channel. The restricted calculation knows only ratios among launches and applies the slow calibration to both twins.

| Model on 16 systems | Systems with any error above 0.01 | Largest first probability error | Largest fringe error |
| --- | ---: | ---: | ---: |
| Extra reference, balance vs timed | 0 | <1e−10 | <1e−10 |
| Slow calibration on both | 8 | 0.08023 | <1e−10 |
| Ignore material memory | 8 | 0.02227 | 0.12030 |
| Extra V phase after calibration | 16 | 0.03299 | 0.17773 |

[Score log](scores.log) gives every comparison by model. Each system contains three probes. The error is the maximum across probes and fields, using Euclidean norm within a vector. Probability, fringe and energy errors have separate units. The additional V phase is a control on transfer of one calibration across materials.

## Replacing the reference and breaking the repair

The [second registration](second.md) folds a straight W guide back to a counter beside the T source. Its link matrices are held fixed by assumption. Count a W capture before T fires. A W miss contributes zero. With nominal launch weights w,t and unknown common multiplier s, the probability is

    C(s) = w/(w+t) ∫ f(u) exp(−s t u) du,

where f is the W post-release capture density. The prefactor counts W launching first among W,T. Memorylessness of the T release supplies the remaining survival factor. If capture has positive mass at positive durations, this decreases strictly with s. It therefore identifies one constant ratio, conditional on the transfer model. The predictor uses a shifted matrix inverse expressed in modes. Its shared software converts the inferred strength into the primary parameterization algebraically. No additional observed loss pilot goes into the new inversion.

Twelve fresh constant cases agreed within 1e−7. The ideal success probabilities at s=0.06, 0.42, 2.8, 22 were 0.10769, 0.05050, 0.001842 and about 0.000000312. At the fastest setting even a 99% chance of seeing one success would take about 14.76 million independent trials. Exact identifiability leaves severe experimental uncertainty.

A mixture of the slowest and fastest settings can match either intermediate pilot. The source factor is drawn once per trial, shared between sources. Conditional independence holds only given this factor. We average the resulting ordered probabilities, never products of separately averaged histories. All six matched mixtures preserved single-probe records and launch ranks. All six broke first-click predictions. Five exceeded 0.01 on the ordered complex correlation. Pure model forecasts for the matched constant and mixture are identical. [Detailed challenge](challenge.json) stores both truths.

**Exploratory diagnostic.** If two independent copies of the comparison share one source draw, double-success probability minus squared single success equals Var(C). Its predicted excesses here are 0.002888 and 0.000195. Zero variance would force constant C and hence constant s under the strict monotonicity hypothesis. Conditional independence and shared fluctuations are extra premises. A finite quantum source could violate either.

## What energy and distance contribute

The same coherent populations determine capture, misses, impulses, kinetic energy and storage. At each site a carrier momentum label p is balanced by −p on a support of twice the carrier mass M. The kinetic shift 3p²/(4M) enters the generator. Removing the hopping part of the outgoing energy gives a spurious excess of 0.131–0.513 energy units. For postlaunch ρ and H measured relative to 8q, the no-click equation implies

    d Tr(Hρ)/dt = −Re Tr(Γ Hρ).

The initial localized state has zero excess energy. Final surviving population vanishes. Integrated outgoing excess therefore sums to zero. The largest individual bin correction is 0.04713. The external controller exchanges the opposite amount in each bin. The complementary assignment of 4q storage on capture, kinetic energy and residual heat is stipulated. It does not independently measure heat. The bare-energy partition closes by construction. Launch reservoir, reset cost, microscopic detector dynamics and the mechanical origin of hopping are missing. This limits any thermodynamic or gravitational claim.

| Physics area | Supplied dynamics and evidence | Next independent observable |
| --- | --- | --- |
| Mechanics, waves and optics | Coherent links and balanced longitudinal labels. Mean terminal impulse 0.742–2.623 | Independently measured moving support and transverse torque |
| Relativity and geometry | One rod sets link length. Separate coordinate survey gives squared spans 16/5 and 2/5. Mirroring reverses signed area at fixed span | Frame changes and two-way light propagation with a finite-speed model |
| Quantum measurement, information, atoms and materials | Prescribed quantum law, two internal rails, material memory and Born readout | Disturb the finite source and erase recoil coherently |
| Electromagnetism and field theory | Static link phase, common site rephasing verified. No dynamical gauge source or independently derived ℏ | Source-dependent loop phase and field energy |
| Statistical mechanics and thermodynamics | Markov losses, controller balance and classical drift | Reservoir calorimetry, reset entropy and correlated repetitions |
| Condensed matter, fluids and plasma | Fixed guide, no collective medium response | Propagation under measured density changes |
| Nuclear, strong and weak interactions | No particle or nuclear interaction law derived | Branching probabilities on an independently calibrated transition |
| Gravitation, astrophysics and cosmology | No stress source, dynamical metric or expansion. No inference of G or c | One finite redistribution predicting matter and radiation response |

The clock analysis assumes a Euclidean fixture and a shared junction. The spatial survey shares the fixture design. Neither distance nor Lorentz symmetry emerges here. The open-system equations have no demonstrated relativistic causal cone. No observational comparison is justified yet.

## Reproduction and scope of proof

Unzip the archive, enter LAW-0089 and run `bash verify.sh` with [these versions](environment.txt). The script validates hashes, regenerates both registrations and results in a clean temporary directory and checks the formal outputs. Float bytes depend on environment. The raw grids for the first test end at 384 and 480 benchmark units. Refinement changes rounded to zero at 12 decimal places. [Audit](audit.log) includes unrounded examples, gauge, update permutation, global rescaling, phase nulls, rod and energy checks. The secondary [initial cutoff failure](failure.txt) occurred at the slow launch, whose unlaunched fraction alone was exp(−0.0096×480). Extending to 3360 resolved it without changing predictions, thresholds or cases. No cutoff was interpreted as a missed detector.

[Primary protocol](protocol.md) · [Cases](cases.py) · [Forecasts](locked.json) · [Timed rows](direct.json) · [Second forecasts](future.json) · [Independent comparison](assess.py). Rows follow cases.py, with the fast twin second. F and ordered are real and imaginary parts. Loss order is S,U,D,L. The final work entry is the D hit. The two code paths were written by one author. External review remains open.

[Lean](Order.lean) checks 17 statements including a general indistinguishability obstruction, uniqueness conditional on strict monotonicity, finite zero-variance rigidity for integer-scaled lists, and scaled ledger identities. [Z3](order.smt2) checks 11 exclusions and two constructive controls. The [solver outputs](solver.log) are independently replayed in [audit.py](audit.py). These proofs cover algebraic subclaims. The physical mapping, continuous integration, strict decrease of the Laplace transform and numerical enclosures rely on the analysis and code above. No canonical T/G allocation. Manuscript on hold.
