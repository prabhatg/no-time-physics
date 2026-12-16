# Two finite reservoirs and one uncalibrated detector

[Forecast](plan.md) · [Lean](Shell.lean) · [Exact checks](guard.py) · [All results](scores.csv) · [21 histories](sites.csv) · [Risk and entropy](check.log) · [Replay](replay.sh)

**Conditional result.** Two occupation fractions per site replace a calibrated frequency. A hidden 15% common gap error cancels. Equal source temperatures, transmission, a stationary metric and shell preparation are still supplied. At the original readout bit budget, the trial repairs 20/21 failures, exceeding our forecast. But even complete independence across trains gives **at most 2.073% probability of repairing all 21 simultaneously**. At ×512 the simultaneous probability exceeds 97.46% under uniform shell preparation.

## The mechanism

At each old site of radius r in the aperture of a station centered at R, use one local bosonic band at inverse temperature 2πr. Receive another at the same unknown local frequency g from that station center. A stationary redshift gives source frequency gr/R. Assume both centers produce the same unknown inverse temperature b. For a mode with log intensity parameter y=βω, the canonical occupation weights are proportional to exp(−jy) for j quanta. Hence the nonvacuum probability is exp(−y). The ratio of the two negative logs at a site is

    (2πrg)/(bgr/R) = 2πR/b.

Average these ratios within each station, then divide far by near at each gap. No value of g, b, r or R enters the reader. The generator supplies R=1/2,1 and b=π√2, with g=.4,.6 near and 23/20 times that far. Receiver matching is required separately at each site. Changing only the far local inverse temperature by 20/23 gives a detectable 40/23 ratio. Multiplying both far temperatures' inverses by 20/23 and both far gap factors by 23/20 preserves *every* measured probability and finite shell specification at that changed true ratio. Equal preparation is indispensable. An external comparison of the two source temperatures could disallow that rival.

## Finite energy and entropy

Prepare M=n+n/16 equal-frequency modes with K quanta, uniformly mixed over all weak compositions. For target y take K=nearest((M−1)/(exp(y)−1)). Each train has fixed energy Kω above vacuum, with ω=g at the detector or gr/R at the center. Transport is assumed lossless and stationary. This is a closed finite source for each channel once initialized. It requires tailored narrow bands and initial conditions. Preparing a thermal beam from a common source with these exact shells remains open.

A degenerate blank bit flips iff the mode has at least one quantum. The unitary controlled permutation commutes with free energy. No mode loses energy and no independent phase standard enters the observation. The bit must be available and the gate supplied. Repeating on a mode retrieves its old reading. At 32768 samples per train per site per gap, local and reference together use 65536 bits. The [energy ledger](check.log) separates centers and redshifts local energies to center units. Combining centers as if they shared a proper energy standard would be incorrect.

The shell has U=K+M−1, entropy log binomial(U,K) in natural units. Requiring j specified positions occupied consumes one quantum at each, leaving binomial(U−j,K−j) states. This inclusion probability equals the jth falling-factorial ratio of K and U. Inclusion-exclusion therefore makes all n bits equivalent in law to sampling n items from K marked among U without replacement. Their count is hypergeometric. The reader substitutes observed occupied fraction for probability, treating any zero or saturated count as failure.

For each train with p=K/U the Shannon entropy of its full ordered bit string lies between n h(p)−log(U+1) and n h(p), with h binary entropy in nats. The upper bound uses subadditivity. For the lower, condition U independent p-bits on their total being K. This modal event has probability ≥1/(U+1) by adjacent binomial ratios. The conditioned law costs at most log(U+1) in relative entropy, which cannot increase by keeping only n bits. Those bits keep mean p. At ×1 on the 21, 17,965,056 modes hold 2,385,801 quanta with shell entropy 6,317,993.3 nats. The 16,908,288 bits jointly hold 4.8940–4.8996 million nats under independent trains. This is an entropy export requirement for erasure without side information at fixed storage entropy. Reversible uncomputation with the train or retaining only a count changes the cost.

## Results and correction

[Sampler](trial.py) keeps all prior masks. Zero or missing readings fail. The raw scores identify successes in both gates, each far/near ratio within 10% of two and larger/smaller ≤1.01. [Detailed counts](sites.csv) include all 21 old histories with radii, center frequencies and y floored in 10⁻⁹ units. Random outcomes are numerical. [Independent recomputation](check.py) uses Arb logs for the classifications.

| Histories | Available | Joint ×1 | Joint ×512 | Joint ×4096 |
|---|---:|---:|---:|---:|
| 21 old | 21 | 20 | 21 | 21 |
| Fixed 256 | 206 | 196 | 206 | 206 |
| Poisson 256 | 205 | 197 | 205 | 205 |
| All 528 | 424 | 405 | 424 | 424 |

Key 373 at ×1 gives 1.98313 and 2.01921. The agreement test fails there. **Correction** to the [previous report](../../LAW-0210/bath/README.md) from recounting [its ledger](panel.csv) with r=12000…12031 as the held-out identifier across dimensions and sizes. Exclude the 16 interleaved r=0 controls. Fixed/Poisson previous ideal unreferenced joint counts are 40/41, ×1 joint counts are 175/168 and ×512 are 206/205. Original 528 and old 21 totals stand. Our provisional check using the first 512 keys also misgrouped rows. The published test uses the identifiers.

## Probability certificates

[Arb](check.py) bounds relative errors of each negative log by .00124 with two tail estimates. For hypergeometric sample H, expanding E[(1+t)^H] for t≥0 and bounding each inclusion ratio by pʲ gives ≤(1+pt)ⁿ. Chernoff minimization gives exp(−n D(q∥p)) at an upper fraction q. Swap successes and failures for the lower tail. Also bound the same event using the complement K−H with U−n draws. Take the smaller bound at each threshold n exp(−y(1±.00124)), including y tick uncertainty and actual K. Union across 516 trains. Each double ratio then has relative multiplier between (L/H)² and (H/L)² with L=.99876, H=1.00124. [Z3](guard.log) checks both gates. At ×1 the union is vacuous. At ×512 it is <.0254 and at ×4096 <2.3×10⁻²⁰.

[Conditional window follow-up](follow.log) at ×1 gives an inconclusive upper probability .981515. The [exploratory stronger certificate](bins.py) uses 13 histories with one site on each side. Log ratio disagreement is the signed sum of eight log(−log(occupied/n)) terms. Bin each signed term by flooring 10000 times its value. Assign lower hypergeometric probabilities in 10⁻¹⁶ units by exact recurrence and interval initialization, retaining at most ±520 counts around the floored mean. Multiply their integer polynomials. If a sum of bins exceeds 100 or plus eight is below −100, agreement fails because log(1.01)<.01. Ignore all other mass in bounding failure below. Multiplying the 13 success caps gives [at most .020730](bins.log) under independence.

**Equal-mean rival.** At the same K, replace uniform compositions by a mixture with exactly one or min(K,M) occupied modes selected uniformly. Distribute the remaining quanta on the occupied modes symmetrically. Choose mixture probability (Mp−1)/(min(K,M)−1) for the larger support. All single-bit means and total energies match. Pair coincidences increase in all 516 channels. With one occupied mode the blank probability is 1/17. Even just those blanks bound simultaneous success under independent rival trains by .04221 at each exposure. A two-mode coincidence measurement distinguishes this rival without a temperature standard. Higher correlations remain untested.

**Scope.** Bath.read, gauge, falling, covariance and aggregate in Lean prove local real identities and inequalities. Z3 and 880 enumerated shell probabilities cross-check the reduction. Statistical tails and entropy arguments are analytical with certified evaluations. Duration uses occupation records, externally available modes and switching. Length uses supplied sites and stationary propagation. A fundamental metric remains possible.
