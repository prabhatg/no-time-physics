# Clock and ruler costs, two-way reference signals and coherence

**Conditional conclusions.** Clock and arm costs are equal for equal angular distances in probability space. At equal *physical fractional change* the ratio varies by a factor above 60 across the shallow probes. A two-sign design removes a common phase offset, at a price that makes every ordinary 256-row spatial gate fail. A coherent source memory would lose contrast during either selection protocol. The data constrain that coherence from above. They do not prove a unique damping rate or a new law of collapse.

[Forecast](plan.md) · [Lifetime extension](pair-plan.md) · [Spin control](spin-plan.md) · [Algebra](check.log) · [Replay](replay.sh)

## Is any comparison independent of the probe?

**Analytical, with certified local identities.** In the [LAW-0207 three-outcome challenge](../../LAW-0207/info/README.md) each record is return, tagged plus, or tagged minus. Write p=exp(−x), x=Γτ, z=PL, with probabilities p and (1−p)(1±V cos z)/2. First set V=1 and choose 0<z<π. One-trial Fisher distance satisfies

    ds²=dp²/[p(1−p)] + (1−p) dz² = du² + sin²(u/2) dz²,
    u=2 arccos √p.

The square roots of the probabilities are the Cartesian coordinates of a unit sphere with polar angle u/2 and azimuth z/2. This gives a constant Fisher curvature 1/4. Any monotone differentiable return function that changes only p admits the same local geometry. At equal small statistical displacement |du|=√(1−p)|dz| the information cost ratio is exactly one. This is a consequence of the common outcome alphabet. It requires calibration to convert to physical units.

There is an exact finite version for the affinity bound. The affinity of a phase change δ is H=p+(1−p)cos(δ/2). A change of return probability to q=cos²(arccos√p+arccos H) costs exactly the same in the affinity criterion whenever that sum of angles lies in [0,π/2]. Indeed √(pq)+√((1−p)(1−q))=H. Both require N≥ceil(log(.6)/log H) trials for two individual errors ≤10%, by TV≤√(1−H^(2N)). For δ=.24 the eight calibrated matches are [checked](cost.log). Equal affinity does not imply equal optimal error at each integer N.

**Certified counterexample.** At equal fractional precision the ratio of local Cramér–Rao sample costs Ntime/Nlength for regular estimates is

    I(log L)/I(log τ) = z² [2 sinh(x/2)/x]².

This uses diagonal information and known Γ, P, branch and offset. The bracket squared increases strictly from 1 for x>0 by its positive power series. For every probe with Γτ≤.345 it differs from unity by less than 1%. [Arb](cost.py) evaluates the exact expression for L=.24, τ=(log 2/.00011638)m/√(m²+P²) and Γ=.00011638 or .00007639. These are the earlier exponential controls. The pulsed panel below instead retains the prepared spectral return law.

| m | P | Local cost ratio | Ratio divided by z² | 25% affinity cost ratio before rounding |
|---:|---:|---:|---:|---:|
| 1.99 | 1 | .05946 | 1.03238 | .06949 |
| 1.99 | 8 | 3.69501 | 1.00234 | 4.17571 |
| 1.50 | 1 | .05829 | 1.01200 | .06697 |
| 1.50 | 8 | 3.68856 | 1.00059 | 4.14251 |

Finite fractional alternatives multiply either τ or L by 1.25. The affinity cost ratio is log H_length / log H_time, a ratio of necessary lower bounds. The [prior explicit classifiers](../../LAW-0207/info/classifier.log) independently bracket the reversal with actual decision rules. Reduced known V multiplies the local ratio by V² sin²z/(1−V²cos²z), making even the short-age relation apparatus-dependent. Unknown phase or lifetime prevents absolute inference. There is no universal physical ratio for this class.

## Two-way closure and opposite translations

**Assumed dynamics.** Use the [previous packet model](../../LAW-0209/records/README.md), with a unit-energy pulse emitted at e, instant active echo at station event t and receipt at r. If station distance at that event is d and the outbound and return delay are f,b, then e=t−d−f and r=t+d+b. The midpoint recovers t for reciprocal delays even for a receding station. A trigger pair with changed asymmetry biases the inferred gap by half the change of b−f. For example (t,d,f,b)=(10,4,1,2) and (11,3,3,2) give the same (e,r)=(5,16). This is an echo-only rival when geometry and delays are unknown. The calibrated panel prescribes launches yielding the original event gates with zero excess delay. Midpoint checking does not supply the desired launch schedule in advance.

Each spatial attempt prepares a momentum pair with translation orientation chosen ± at random, preserving the magnitude 5 and nonreturn law. Set the otherwise unknown fixed offset β=.35. The conditional plus fractions are (1+cos(±5L+β))/2. Within the assumed principal domain 0<5L±β<π, the two arccos angles add to 10L and their difference gives 2β. Ignoring the offset using just positive settings biases the ideal length upward by .07, a 29.17% error. If offsets can depend on signed momentum, a change L→L−D and β±→β±±5D preserves all records. Two directions do not calibrate a linear phase drift.

**Numerical sampling and certified decisions.** [Input](panel.csv) is the full prior panel with unchanged masks, launch opportunities and failures. [Trial code](echo.py) retains each original S and M count by category and R tag count before losses. The phase bits are newly drawn due to the changed design. A common 1/32 outage per row reuses the previous seed. Otherwise thin independently at (7/8)^4 for a clock attempt and (7/8)^5 for an arm attempt. Reserve four slots per attempt for two launches and two echo receipts, and one extra phase signal per arm attempt. A missing echo invalidates that attempt. No postselection on history, replacement of blanks or free retries. Clock log ratio targets 1/√2 and arm targets .24. Require 10% accuracy on 90% of each group. [Independent inversion](totals.py) uses Arb and the principal half-angle identity to check the integer decisions.

| Long panel | m=1.99 time / arm / both | m=1.50 time / arm / both |
|---|---:|---:|
| Fixed 256 | 3 / 0 / 0 | 9 / 0 / 0 |
| Poisson 256 | 6 / 0 / 0 | 6 / 0 / 0 |
| b=16, 32 | 24 / 28 / 24 | 20 / 31 / 20 |
| b=64, 32 | 32 / 32 / 32 | 30 / 31 / 30 |

[All 2624 rows](echo.csv) · [Totals including original eight and ladders](totals.log). All short rows are blank. Across 1312 long rows success counts are 177 / 190 / 134. One-sign arm successes are 16 overall, zero in either b=64 panel. Ordinary shallow Poisson successes fell from 9 / 5 to 6 / 0 relative to LAW-0209. Exposures and required phase information have changed. Neither this loss model nor its particular draws are a statistical guarantee.

At b=64 per mass the panel reserves 1,047,657 attempts and resets, 4,647,813 unit-energy packet slots, and 3,009,684 readout bits. This charges two bits per attempt and two extra per arm including orientation. It covers a fixed-length outcome code with blanks. Echo power, synchronization and source energy are separate physical resources. If all reserved bits are randomized and then reset reversibly against temperature Θ, erasing those independent unbiased bits costs at least 3,009,684 k_B Θ log 2 in heat. This is a conditional memory benchmark. For the actual sparse, correlated code the entropy can be lower, and neither a bath nor a reset machine is derived.

## Measurement as a test of conditional coherence

**Analytical reduction.** Suppose a degenerate two-branch quantum memory coherently controls which hypothesis prepares a fresh ancilla per trial. Use the isometry |j⟩→|j⟩Σ_y √p_j(y)|y⟩, completed to a unitary on a larger space. An external pump supplies the energy. Discard each pointer, preserving the memory. The off-diagonal matrix element is multiplied by H=Σ_y √(p₀p₁). Extra phases and hidden marks can only decrease its magnitude, by Cauchy–Schwarz on each observed label. This gives an attainable upper bound under the specified QND model. An unobserved orthogonal flag can reduce it to zero at unchanged observed statistics. For independent fixed cadence f the decoherence rate of the maximal-contrast model is −f log H. For Poisson cadence of mean rate f with aligned overlap, averaging H^N instead gives f(1−H).

**867-herald control.** [Exact selector](sorter.py) and [interval calculation](coherence.py) use the prior [three-label protocol](../../LAW-0208/color/records.md) at exactly half efficiency. The line weights are proportional to w(50−s)^(3/2), with common (s,w)=(8,1024), plus (32,64) or the split (25,25),(39,39). Each trial labels A, B or silent, including timeouts. The decisive rule first reaches the 2.5% gate at 867 for this half-efficiency pair. The split risk is .02505889 at 866 and .02490260 at 867. The previous uniform efficiency and correlated shutter controls still apply.

If the source emits distinguishable lines before sorting, assume mutually orthogonal records of s and no additional phase between branches on the common line. The overlap is then the geometric mean of the two common-line probabilities. A second unitary dilation can write just the observed labels directly, increasing the overlap without changing the label law. To include stopping after three informative events, let p and q denote the informative and silent overlap contributions. Set W₀(n)=W_j(0)=1. Then W_j(n)=q W_j(n−1)+p W_(j−1)(n−1) with distinct history registers. W₃(867) is the maximal contrast under these stopping and phase conventions.

| Ancilla | −log H per attempted herald | Fixed 867 contrast | Stopped contrast |
|---|---:|---:|---:|
| Full line marks | .01678417 | 4.789×10⁻⁷ | 6.818×10⁻⁶ |
| Direct A/B/silent pointer | .00633820 | .00410635 | .02169712 |

**129511-pair control.** Keep the [previous ideal pooled lifetime test](../../LAW-0209/radiation/README.md) and its one-loop multipliers Kp, Ko. The normalized lifetime density λ exp(−λt) gives affinity 2√(λμ)/(λ+μ). Comparing a common rate multiplier c to the spin-dependent pair gives maximum overlap at c=√(Kp Ko), because (Kp+c)(Ko+c)−c(√Kp+√Ko)²=(c−√(Kp Ko))². Thus H_max=4√(Kp Ko)/(√Kp+√Ko)². This gives −log H_max=.000020893735 per pair and contrast ≤.06680560 after 129511 independent pairs. Substituting the published central rates divided by the prior tree rates gives .05694597 for the empirical scale. One pair per sum of the two central mean lifetimes, interpreted as a fixed cadence, gives a matched decrement of .00014696 per microsecond. The lifetime classifier's 1% error and this contrast concern different statistics.

**Physical check.** Ordinary positronium is not a coherent superposition of hypotheses. For one actual para/ortho superposition whose two orthogonal annihilation sectors are traced out, the unconditioned surviving off-diagonal decays as exp[−(Γp+Γo)t/2] in the absence of extra dephasing. Using [singlet](https://doi.org/10.1103/PhysRevLett.72.1632) and [triplet](https://arxiv.org/abs/0805.4672) central rates yields 3998.97005 per μs and a 250.0644 ps e-fold. [Spin control](spin.log) gives contrast .36813950 from the one-loop rates at that time. Independent phase flips could instead halve the coherence time at identical decay populations. This is a prediction conditional on spin preparation, phase tracking, absence of pickoff and the stated dissipator. The rate inputs are not coherence data.

**Atom comparison.** [Kokorowski et al., PRL 86, 2191, Eqs. 9–10 and Fig. 4](https://arxiv.org/pdf/quant-ph/0009044) report sodium contrast fits with κ′/k₀=1.71(5), 2.39(5) at respective mean photon counts 4.8(2), 8.1(3). With their acceptance and Gaussian approximation the effective decrement per mean photon is (2πκ′d/(k₀λ))²/(2n). At d/λ=.02 it is .00481 and .00557, and at .05 it is .03006 and .03480. Equating that decrement to the 867 fixed-herald models gives equivalent spacings .03736 and .03472 for line marks or .02296 and .02134 for direct pointers. For the paired-lifetime bound the corresponding spacings are .00132 and .00123. These values are inside the plotted horizontal interval. The latter is a near-zero extrapolation, with no demonstrated contrast resolution at this level. This is a scale comparison at fit centers, not a fit to individual atoms or an identification of photons with heralds. A discriminator would hold the three label frequencies fixed while changing the hidden line marking in a coherent controlled source and measuring unconditional fringe contrast. No such readout is in the inherited data.

## Verification and emergence

Lean dependencies on prior campaign declarations are empty. [Clock](Clock.lean) imports Std and proves reciprocal delay and resource identities. [Arm](Arm.lean) imports Std and proves signed cancellation and the drift ambiguity. [Measurement](Decoherence.lean) imports Std and checks finite monotonicity and power recursion. [Z3 and SymPy](check.py) test the probability algebra. [Arb results](coherence.log) concern the stated models at fixed input values. The sphere geometry, QND realizability, recurrence, energy ledger and spin dynamics are analytical reductions. Run bash replay.sh with the pinned parent environment.

Time uses returns and two-way signal records with supplied launch calibration, speed, gate, preparation and echo discipline. Length uses phase and tag counts with supplied momentum, orientation, offset class and branch. The measurement clocks require decay or marked event records with an external conversion to seconds. Causal order gives opportunity counts and masks. No absolute time or length is inferred without calibration. A fundamental metric can reproduce all these records.
