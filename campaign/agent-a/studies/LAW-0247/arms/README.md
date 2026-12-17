# Finite two-arm ranging with unknown normalization

[Forecast](plan.md) · [Lean](Budget.lean) · [Axioms](Budget.log) · [Arithmetic and Z3](costs.py) · [Results](costs.log)

**Conditional mathematical result.** The return order through 27 round trips per arm suffices for a finite separation guarantee against one bounded class of aliases. Neither exact irrationality nor known count intensity is needed. The largest difference in normalized count means exceeds **2.37945 × 10⁻⁴¹**. This is a conservative lower bound on a discrepancy, with no demonstrated detector. Even discriminating the specified oscillation from flat space with both errors ≤1% requires **over 9.55 × 10⁵⁵ expected baseline tags** under independent Poisson sampling. That cost persists if an oracle reports every tag coordinate. Unknown time-dependent retention can erase the evidence completely.

This independent mathematical audit received the [LAW-0246 cross-arm identity](../../LAW-0246/arms/README.md) and the request for finite precision and a physical obstruction. The evaluator and normalized filter derivation are new. All statistical statements below describe synthetic experiments.

## What the observer gets

The emitter launches two pulses at one event. Retain the return labels Aₙ and Bₘ, their joint order and counts between pairs of these events. No remote timestamps, arrival phases or arm lengths enter the fit. Assume simultaneous launch, unchanging conformal round-trip periods 2 and 2r in units of the first half period, and a homogeneous Jordan geometry with constant Poisson retention per proper four-volume. Use the same causal cone for the sampled diamonds. Probe speeds need only give the indicated periodic returns. The ratio r can encode unequal propagation speeds, fixed delays or unequal lengths.

The test applies when A₂₄ precedes B₁₇ and B₁₂ precedes A₁₇. Thus **24/17 < r < 17/12**. Both the candidate and rival get this bracket independently. Width 1/204 follows by subtraction. Extra order can only narrow it. A₁₇ before B₁₃ is already implied. Reversed labels, ties or unresolved comparisons fail this calibration. The bracket includes √2 and rationals.

Compare the following prescribed scale factors over every preparation. Set ε=7.65 × 10⁻²⁹ from the parent's illustrative full-halo scale. This is a conditional amplitude, without an abundance inference.

* Target a=1+ε cos(η+φ) at dimensionless x=1 with arbitrary fixed launch phase φ.
* Rival a'=1+Σ bⱼ cos(xⱼη'+φⱼ), at most three lines, 0<xⱼ≤12, |xⱼ−1|≥1/2 and Σ|bⱼ|≤3ε. Independent phases and overall intensity are allowed. This includes a flat control.

Ratios use each model's own first half period. The gate means are μ times an integral of a⁴, where μ>0 is its unknown flat one-return count. Let Sₙₘ be the gate mean divided by the mean between launch and A₁. Write q for that reference mean divided by μ. Hence (1−3ε)⁴≤q≤(1+3ε)⁴. All reported S are in [0,B] for B=2·39⁴ because |rm−n|<39. Repetitions must preserve the phase and intensity within a model. A flat reference known externally is unnecessary.

## Why a rival cannot fit every gate

**Analytic reduction.** Put d=rm−n. The unit density integral is d⁴. A unit signed density line at frequency x contributes

    (12/x⁴) [(x²d²−2) zⁿwᵐ + z²ⁿ + w²ᵐ],
    z=exp(ix), w=exp(irx).

This is the parent midpoint integral in first-arm flat count units. Divide by the model's q. Keep it exact while expanding the numerator a⁴ into 1+4(a−1) plus a tail. At positive target frequency the complex density coefficient has magnitude 2ε independently of phase.

**Chord bound, analytic with Z3 exclusions.** Every signed rival y obeys |1−y|≥1/2 and |1−y|≤13. Its node is (exp(iy),exp(ir'y)). At least one of its two half chord distances to the target is ≥1/8. Indeed set D=(1−y)/(2π), F=(r−r'y)/(2π). If both distances were smaller, the inequality |sin πt| ≥ 2 dist(t,ℤ) would put D,F within 1/16 of integers p,q₁. Then |p| is 1 or 2 and

    |q₁−r'p| < (1+17/12)/16 + 1/(204·6) < 1/6.

This is impossible over the bracket, even at |p|=2. The Z3 query permits any integer q₁. For each pair ±y one sign has at least 2/5 half chord in the first coordinate, since the half chord between the target and its conjugate is sin(1)>4/5 and the pair is conjugate. The target's half chords from 1 exceed 2/5 and 3/5 on the two axes. Use sin t ≥ t−t³/6 on [0,1], obtained by integrating cos t ≥ 1−t²/2.

**Filter identities proved in Lean.** For a forward shift E and unit v, apply (E−v)/2. Its action on a bounded grid is a contraction on the remaining interior. On a quadratic carrier it multiplies the leading coefficient by (u−v)/2 where u is the carrier multiplier. Three such filters kill the carrier if u=v. Two matched first-axis filters extract half the absolute leading coefficient. See Budget.contract, action, response, wipe and extract.

**Finite comparison, analytic assembly.** Start with the difference S−S'. Apply one ordinary normalized difference along n and four along m. Endpoint terms die, and the fourth-degree baselines vanish independently for both geometries (Budget.baseline). For the target conjugate and every signed rival choose a separating axis from the chord bound, then apply three filters matched to that unwanted node. Finally extract the target with two first-axis filters. These need at most 24 shifts along n and 25 along m. Zero-frequency constants have already disappeared. No measured phases or fitted frequencies are needed to acquire the grid. The filters witness separation for each proposed rival.

Since q<2, the target output magnitude for the linear numerator is at least

    6ε · (2/5)(3/5)⁴ · (4/5)³ · [(2/5)(1/8)]⁹ = 2.379456 × 10⁻⁴¹.

The exact density tail is bounded by 7(3ε)². Both models together contribute at most 4·7(3ε)²·39⁴ < 3.412 × 10⁻⁴⁸ after division by q and contraction. Subtracting gives the claimed separation g in [costs.py](costs.py). This bound includes kinematic fourth powers in a prescribed metric. New dynamical backreaction or systematic retention variation of comparable size requires a separate allowance.

## A finite decision rule even with losses

**Conditional statistical bound.** Count a complete preparation only when all 54 round trips succeed. Independent per-leg delivery .99 gives .99¹⁰⁸≈.33775. Use separate pairs of completed preparations for each cell. The first reads that cell, the second reads the reference. Direct interval counts need no shared tags between preparations. Given the sum of two independent Poisson counts, the cell count is binomial with probability P=S/(1+S). This follows by dividing the joint Poisson probability by the probability of their sum. A gap g in S gives a gap h=g/(1+B)² in P by Budget.fractionGap, here h>1.11147 × 10⁻⁵⁴.

For each cell keep whole pairs until the total first reaches M=ceil[13/(2(h/4)²)], about 8.42 × 10¹⁰⁹ counts. Conditional on every pair total, pooling gives a binomial at that total exposure. The stopping rule sees only totals. The two-sided tail for error ≥h/4 is ≤2 exp(−13). To derive it, the centered Bernoulli log moment generating function has zero value and slope at zero and second derivative bounded by 1/4 (the tilted Bernoulli variance). Integrate twice, apply the exponential Markov inequality to the sum and optimize the tilt. Summing over 784 cells gives failure probability <1%. Choose the closer model class by maximum cell error, using infima. On the good event the wrong class is separated by at least 3h/4. This is an information guarantee, without a claim of efficient global fitting.

With μ=.802 as in LAW-0246, each pair total has mean at least μ(1−3ε)⁴. A rate-ν Poisson process crosses M after expected continuous exposure M/ν, so rounding upwards costs at most one extra pair. Multiplying by two, the cell count and inverse delivery probability gives a sufficient expected budget below **4.88 × 10¹¹³ launches**. This loose construction sets no practical sensitivity record. Positive delivery and intensity give almost-sure completion with unlimited attempts and reliable reset. A loss flag or external reset mechanism is a supplied resource. Silence alone leaves acquisition unresolved. If a campaign is capped, report incomplete acquisitions separately. The error guarantee applies to the stated uncapped rule.

## A physical information obstruction

**Analytic bound with Arb constants.** Compare flat and target at identical geometry, retention and pulse losses. Even giving every coordinate of every Poisson mark in the whole acquisition diamond can only improve inference. This oracle uses the same conformal coordinates under both models. Counts and causal comparisons are functions of its records. Additional proper-clock readings are outside this lower bound.

Let dμ₀ be the flat intensity measure. With x=a⁴−1 the expected flat log likelihood ratio against the target is

    ∫ [x − log(1+x)] dμ₀ ≤ 8.05 ε² ∫ dμ₀.

Indeed the likelihood ratio contains the integrated intensity change and one factor 1/(1+x) per mark. The bound follows from |x|≤4.01ε and integration of t/(1+t). For sequential acquisition, sum the conditional expected log ratios over trials reached under flat. The decision to acquire each trial precedes its marks. Finite expected baseline exposure permits summing absolute expectations by the bounded per-mark log ratio. Infinite exposure already satisfies the lower bound.

Coarsening to a binary decision decreases relative entropy by convexity of t log t. With both errors ≤.01 the binary relative entropy is minimized at the nearest allowed probabilities .99 and .01, giving .98 log 99. Hence the expected flat exposure exceeds **9.55 × 10⁵⁵ tags**. This holds even at a known phase. The encompassing diamond runs from launch to B₂₇ and contains every cell, so its flat mean is at most .802(27·17/12)⁴ under the inherited calibration. Over **5.56 × 10⁴⁹ complete grids** in expectation are necessary, and over **1.64 × 10⁵⁰ launches** under independent .99 delivery if incomplete grids are discarded. Overlapping gates cannot be counted as independent evidence.

**Conditional hardware cost.** Suppose each mark writes a separate orthogonal state within T≤9.3 ps, the approximate full window for a light half path of 36.33 μm at the largest allowed ratio. For a pure ready state with time-independent nonnegative Hamiltonian measured above its ground, zero return overlap implies 1=⟨1−cos(HT/ℏ)⟩≤⟨H⟩T/ℏ by the spectral decomposition. At ℏ≥1.054 × 10⁻³⁴ J s, summed mean energy exposures exceed 1.08 × 10³³ J. This sums per-write energy scales. It gives no bound of that size on net dissipation, peak stored energy or a reversible analog accumulator. The Poisson information obstruction survives removal of this hardware model.

## Attacks and emergence

* **Exploratory tolerance.** If each true gate mean and its reference incur independent unknown relative biases of magnitude ≤δ, then each S moves by at most 2Bδ/(1−δ). A bias budget of 10⁻⁴⁹ per gate leaves a separation above 2.19 × 10⁻⁴¹ after allowing both models to move (rational check). This is a sufficient tolerance. The quoted sampling budget assumes zero bias. An arbitrary adversarial efficiency larger than this tolerance requires another analysis.
* **Retention.** Direct counts with one fixed unknown thinning fraction preserve S. Losing shared tags removes the covariance route to cross means if only individual-arm counters survive. Independent thinning of a common process can still leave correlations. An unknown space-time-dependent retention can erase the complete count law. Set its probability to (1−3ε)⁴/a⁴ in each model. The resulting intensity and order are identical on equal geometry. The Z3 witness illustrates this at two densities. One must independently bound retention drift or measure another channel.
* **Bandwidth.** The rational r=41/29 inside the bracket gives a common temporal phase alias at frequency shift 2π·29. It defeats the chord bound outside this band. A phase alias alone need not match every count coefficient. The parent gives a full blind example. Without a frequency gap, arbitrarily nearby lines approach the same finite data continuously.
* **Duration.** Launch and return labels alone bracket a dimensionless period ratio under fixed conformal cadence. They give no seconds. The held-out first A clock increment relative to its flat value is 1+ε sin(1) cos(φ+1) for the target, by integrating a. A 100 THz clock over a 36.33 μm light arm would shift by at most about 1.6 × 10⁻²⁷ cycles. No phase estimate or clock detection is asserted.
* **Distance.** Equal speeds and negligible delays would convert the period ratio into a path ratio. Alternatively B length 41/58 at speed 1/2 gives the same return periods as length 41/29 at speed 1 relative to a unit A. Budget.speed proves the scaling. The causal sampling geometry was supplied separately. Without common propagation, neither an independent length ratio nor an absolute length follows. A fundamental metric with the same records remains possible.

**Replay.** Run `bash replay.sh` or `bash replay.sh --skip-lean` using the parent pins. The full replay also requires initialized Mathlib 4.19.0. The shorter one checks the archived eight axiom reports. The [log](costs.log) records three Z3 exclusions and three witnesses, exact rational bounds shown rounded and four Arb lower endpoints. The integral and statistical derivations remain analytic. No independent physical validation of an accessible count sensor exists here. A calibrated variable retention process is the strongest open challenge.
