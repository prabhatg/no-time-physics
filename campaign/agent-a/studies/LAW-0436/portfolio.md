# Eight experiments with one common decision standard

**First choice for a lab with a heralded source and fast polarization control already installed** is the order test. For the most direct test of whether an occupied channel is necessary, choose the bypass experiment and include the deletion control. Neither result would select a spacetime origin. There are no new hardware observations.

![Decision information per budget and week](portfolio.svg)

## Ranked proposals

A project buys one decision on a particular mechanism. The alternatives, rates and budget allowances were [fixed before the ranking run](gate.md). A trial is the indivisible independent unit specified below. Choose **one** design and one setting in advance. Each line is a separate size guarantee conditional on calibration and independence. Positive means at least k successes in n trials.

|Rank and LAW|Platform and mechanism|n|k|Size|Power|USD|Weeks|Bits/$1k|Bits/week|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|1 · [0430](../LAW-0430/lab.md)|Photons, counts alone vs order memory|52|35|.008767|.990140|2,800|2|.330|.462|
|2 · [0424](../LAW-0424/lab.md)|Microwave, straight vs crossed hidden wires|11|6|.006847|.993153|6,500|4|.145|.235|
|3 · [0427](../LAW-0427/deletion.md)|Six-mode photonics, cut vs bypass|8|3|.005788|.993580|9,800|6|.097|.158|
|4 · [0434](../LAW-0434/observations.md)|Optical loop, bounded history vs repeatable drift|9|5|.007485|.992515|12,800|7|.073|.134|
|5 · [0432](../LAW-0432/relay.md)|Fermion circuit on qubits, blind vs prepared relay|52|35|.008767|.990140|14,500|9|.064|.103|
|6 · [0433](../LAW-0433/window.md)|Three-qubit simulator, exact isolation vs positive response|843|456|.009563|.990079|18,000|11|.051|.084|
|7 · [0429](../LAW-0429/experiment.md)|32-site simulation, cage vs interacting escape|113|5|.005756|.990587|29,000|16|.032|.058|
|8 · [0435](../LAW-0435/laboratory.md)|Number-resolved circuit, two reflected preparations|13,017|6,642|.009863|.990013|32,000|20|.029|.046|

**Budgets** are scenario inputs for equipped groups. In rank order allocate 20, 40, 60, 80, 100, 120, 200 and 240 hours at an assumed $80/h plus $1,200, $3,300, $5,000, $6,400, $6,500, $8,400, $13,000 and $12,800 for incremental parts and access. They include a planning allowance for calibration and analysis. Capital purchases, institutional overhead and failed redesigns are excluded. No vendor quotes or access commitments. The scores compare capped information, so cost and setup time dominate. Doubling 0430's budget keeps it first per dollar. Doubling its duration puts microwave first per week. If .924 bits of order information cost above about $6,382, microwave leads per dollar at its base cost. [All single-cost and schedule doublings](rank.log).

## Statistical specification

For success probabilities p and q at the low and high boundaries, individual likelihood ratios are q/p and (1−q)/(1−p). For x successes, the log ratio is the sum of x logs of the first and n−x logs of the second. It is a log Bayes factor only for those point predictions, with no parameters fitted. Composite rate ranges have tail guarantees by monotonicity. They do not have a prior-independent evidence ratio. Under the high boundary K is expected log ratio per trial in nats. Fisher information for an unknown Bernoulli rate r is $1/[r(1-r)]$, rank one. For a vector of settings entering through r, multiply by $\nabla r\nabla r^T$. Unconstrained efficiencies or biases can absorb a mechanism difference. Each row has zero information on a separate origin label.

|LAW|p|q|LR success|LR failure|K|F(p)|F(q)|Verdict bits|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|0430|.50|.80|1.60|.40|.192745|4|6.250|.923816|
|0424|.18|.82|4.556|.2195|.970462|6.775|6.775|.940923|
|0427|.05|.73|14.60|.2842|1.617475|21.053|5.074|.946331|
|0434|.16|.84|5.25|.1905|1.127595|7.440|7.440|.936387|
|0432|.50|.80|1.60|.40|.192745|4|6.250|.923816|
|0433|.50|.58005|1.1601|.8399|.012871|4|4.105|.920925|
|0429|.01|.10|10|.9091|.144479|101.010|11.111|.935997|
|0435|.50|51/98|1.04082|.95918|.000833|4|4.007|.919706|

With equal prior weights for the two boundaries and verdict probabilities α and w, use mutual information $h_2((\alpha+w)/2)-[h_2(\alpha)+h_2(w)]/2$. It is bounded by one bit. Retaining analog observations may be much more efficient. Costs, odds and endpoint models are declared choices. [Code](rank.py) searches every n through the first feasible one using binomial tails and the lowest deterministic count threshold with size ≤ .01, hence highest power there. The search is numerical. Selected thresholds, adjacent lower thresholds and endpoint tails are checked by exact integer sums and the incomplete beta function. The randomized recording procedures below precede the deterministic verdict.

## Trial definitions and repeat check

See [full protocols](protocols.md) for ranks 1–3. Alternative historical designs below are cross-checks only. Counts have changed because the common decisions fix different risks, efficiency margins or recorded observables.

* **0430.** Correct final order guess, all heralds. Earlier 28/40 at .90 gave size .008295 and power .999912. Here require .80. Unequal losses can identify the setting spuriously.
* **0424.** One independent pair of 1.50 GHz switched and reference readings on the 200 mm fixture. Unlike the 201-frequency calculation this uses only a single sign. Earlier worst-case single-pair error .17750. Coherent drift can invalidate repeated samples.
* **0427.** B click on one two-flip attempt. Earlier 5/14 gave size .0004274 and power .9993283. The deletion intervention is a separate check. Leakage through a supposed clamp is the principal threat.
* **0434.** Use one arrival coordinate. Lock the four one-lap offsets at −18, −1, 1, 18 with biases +.5,+.5,−.5,−.5 to within .02 each. Compare the outer eight-lap bias difference, left minus right, in a randomized pair of launches. Count above 5.45. The repeatable closed family gives ≥6.90061. A history-dependent emulator can match lap one then clip cumulative bias to ±2, giving ≤4 spread. Gaussian error on the difference with SD ≤√2 and negligible additional bias gives tails below .16. Loss of family closure and clock drift are critical. This is a conditional control model, with no claim that an exact nonlinear quantum loop exists.
* **0432.** Use the three-stage prepared occupation relay with phase $2\pi/3$, fixed fermionic signs and no adaptive replacement. After preparation send a fresh fair occupation bit. Record the terminal guess, with a miss always wrong. Calibrate vacuum and dephased controls. The ideal tuned contrast is one. .80 is an apparatus requirement. Earlier 28/40 gave only .956758 power at .80. Correlated preparation or digital leakage spoils the null.
* **0433.** Use the single opposed pair (1,−1), the cited truncated kernel and signed quadrature $X=-2\sigma b\sin(2t)$ in [−2,2]. For independent uniform U record $U<.5+X/4$. Under exact exclusion the mean X is zero. With localization allowance below 1, filtered mass ≥.4 and conditional mean frequency ≤.1 the alternative predicts ≥.320211 before errors. The .58005 boundary leaves only .000011 of mean margin. Without independent spectral and timing control, redesign. Earlier two-sided 1,656-shot bounded-mean test used |mean|>.16. Do not combine it with this one-sided rule.
* **0429.** Launch two excitations together on the left of the fixed signed graph. Compare zero interaction with on-site attraction −8J at $Jt/\hbar=1$. Score coincidence at a different left site. Include lost and split pairs as zeros. Ideal probabilities 0 and .110144 require total systematic error ≤.01, especially hopping leakage. Earlier 7/200 gave size .004296 and power .999852.
* **0435.** One pair of independently prepared replicas conditional on common phase. Score positive exchange as one, negative as zero and zero by an independent fair coin. Unbiased missed readouts give zero exchange and dilute the effect. The ideal high boundary requires the full contrast. Correlated resets can fake it. [Uncoarsened likelihood and original 22,115-pair test](replay.md).

Classical waves already predict the microwave and polarization contrasts, and linear amplitudes can emulate the one-excitation bypass. Ordinary quantum mechanics predicts the modeled circuits, pair dynamics and exchange. The drift inequality uses additional assumptions on the family of states. No design requires a new physical law. Control failures invalidate interpretation. There is no familywise guarantee for running eight designs and choosing the best result.
