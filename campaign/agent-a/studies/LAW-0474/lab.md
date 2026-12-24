# A prospective null test for three laboratories

**Status.** No observed violation. The test has two parts. An integrated five-mode optical network or microwave resonators can test the [selector dynamics](physics.md). Three separate nodes with independent random generators and immutable monitors test the proposed physical conversion. Existing hardware can test controls. There is no known localized source implementing the exceptional response. A conventional selector with software that computes the desired answers is a delayed positive control.

## Timing and record protocol

1. Independently prepare and log N=1,2,3,4 blocks. Assign IDs, the test slot and any pair positions before observation. Reset all memories independently across blocks. Freeze the independent reference bits in advance and retain the raw settings as well as the decoded logical words.
2. At each node physically latch the **entire incoming flag vector** to a separate monitor before the first fresh local setting is generated or released. Use hardware isolation, audit timestamps against the measured skew and bandwidth and independently retain the original pulses. A promise about a later software value is insufficient. Causal communication from an earlier node to a later one is permitted. The ceiling is 2/3 for this protocol. If all flags are locked before **any** choices anywhere, ordinary independence instead gives $2(1-e)/3=1/2$ at the calibration. A spacelike run is a separate, stronger isolation test. Do not use the saturating-order likelihood model for it.
3. For each N collect 3,000 eligible mixed words on one designated slot per fresh block. This takes 4,000 attempts on average per N with fair bits. Count absent, double, ambiguous, late and revoked flags as losses. Continue to draw settings even on failed preparations. Report every attempted block, all timing violations, silences and calibration drift. Missing choices or compromised commitment invalidate the physical inference. A missing flag is never an observed empty pattern.
4. In disjoint runs take 3,000 unconditional designated pairs for each N≥2. Test explicit joint emptiness. Verify the unconditional marginal calibration and the absence of dependence of each flag on its own logical setting. Interleave randomized delays, reversed routes, independent uniform flags, the matched ordered control and the delayed mimic. Run intervention subsets with retained ports monitored and look for disturbance. Closing slots must preserve the old law. Rebuilding a smaller block can change it. Sampling a few interventions cannot certify arbitrary grouped control.
5. In the transfer test route a random share of preparations to a separate vertex/edge counter. Vary pulse area at fixed excitation, and vary photon frequency at fixed pulse area. Test both equalities in [physics.md](physics.md) with independent error bars. Recheck the angular momentum of the drive and supports and energy delivered to pumps, stored modes, escaped radiation, memory and reset bath. A change of score under a cable delay or postselection is an apparatus warning. An earlier flag must remain physically available even if the run is later invalidated.

## Numerical forecasts

The [plan](protocol.md) and [calculation](tests.py) use one-sided binomial size at most 0.001 per test. The four majority and three pair tests together have family error at most 0.007 by a union bound. Expected ideal exposure is 25,000 blocks before calibration, transfer tests and control replicas, about 6.94 hours at an assumed one completed block per second. Account separately for dead time, heralding and repeated settings. There are no measured rates.

Reject the ordered upper bound at **2,080 or more wins out of 3,000**, size 0.000973. LR compares the point forecast to the ceiling at the nearest forecast count. The table reports its base-ten logarithm. Values rounding to unity do not imply exact certainty except for the lossless deterministic arm.

|N|Predicted p|Illustrative wins|log10 LR|Power|Power at 1% independent loss|
|---:|---:|---:|---:|---:|---:|
|1|1|3000|528.274|1|>0.999999|
|2|7/9|2333|38.734|>0.999999|>0.999999|
|3|11/15|2200|13.536|0.9999995|0.999967|
|4|5/7|2143|6.838|0.994539|0.953254|

For the particular source at calibration $P_{00}=(N-1)/[4(2N-1)]$. Test against **independent** slots at 1/16, rejecting at 231 of 3,000 (size 0.000822). At N=2,3,4 the alternatives are 1/12, 1/10, 3/28 and powers are 0.9023, 0.999994, 0.99999999. This tests dependence. The ordered control passes the same pair predictions. The optimality theorem alone does not assert a unique pair distribution.

## What a null result constrains

For a hypothetical 2,000 successes let f denote the fraction of blocks deploying one perfect exceptional slot with a saturating 2/3 background. Use $p=2/3+f/(3N)$. With the initial uniform prior $f\in[0,1]$ the posterior for p is Beta(2001,1001) truncated to this range of p. This is a score-only sensitivity analysis. At fixed e=1/4 the sharp theorem restricts this model to $f\le g=N/(2N-1)$. As a second analysis take a uniform conversion efficiency $f/g$ on [0,1], using the matched ordered replacement for failed conversions. The two posterior upper limits agree to the displayed precision. A frequentist one-sided upper bound inverts the binomial tail at the same background.

|N|Bayesian 95% upper f|Exact frequentist 95% upper f|Matched 95% upper efficiency|
|---:|---:|---:|---:|
|1|0.0500|0.0426|0.0500|
|2|0.1000|0.0852|0.1500|
|3|0.1500|0.1278|0.2500|
|4|0.2000|0.1704|0.3500|

**Limitation.** An arbitrary causal background need only score at most 2/3. A poorer background can hide a real departure. Unknown efficiency, correlations between blocks or unverified timing also break the simple rate model. These upper limits cannot exclude all hidden exceptional processes. A positive excess instead gives the one-sided minimum fraction in [games.md](games.md) after sampling uncertainty is accounted for. At N=4 a saturating background with perfect advance access in just 1/7 of trials can fake the entire mean gap. Timing integrity matters more than nominal power.
