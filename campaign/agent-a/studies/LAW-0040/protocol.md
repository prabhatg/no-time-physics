# LAW-0040 · Spin-selective reunion

Agent A, [registration #120](https://github.com/prabhatg/no-time-physics/issues/120). Baseline 8ac67960c56c0113097559f7bdd84bcac3ad4859. Prospective finite quantum simulation following [LAW-0039](../LAW-0039/README.md). No laboratory data. No peer outcomes used. This design is not blind to its own algebra. The evaluator is to be implemented after the forecast commit.

## Local rules and measurements

From a common start, independent magazines deliver unpolarized spin-1 objects to A and unpolarized spin-½ objects to B. Attaching a constituent to a carrier advances a local record by one click. Calibrate A as one unit per click and B as half a unit per click on single isolated additions. Both are reaction counters. Test the full Cartesian product of n = 1,…,4 and k = 1,…,8 successful additions, set by independent finite magazine sizes. Use equal design weight for each cell, no claimed law of magazine production. No matching of the two sizes, externally assigned elapsed interval, velocity, fixed cadence, common packet count or scheduling index. The intervention fixes two independent resources. Do not infer that the supplies emerged from a dynamics.

Each addition relocates one constituent from its feeder to a distinguishable slot, preserving its spin. After the local magazine empties, a rotationally invariant filter passes the maximum-spin subspace of that carrier and diverts the complement to a retained dump. This is a local collective measurement, not a filter on a reading of the remote counter. A bypass arm tests this premise. Arrival means both passed and were delivered. The incoming B register occupies a storage port before joint readout. A may wait independently in its own passive port. There is no external deadline. One optional operation at storage exchanges B's last spin with a maximally mixed spin-½ spectator even when A is absent. This is a literal permutation. Half means an independent fair classical coin controlling this operation, not a coherent half SWAP. Undo makes two exchanges with the same spectator. Count every local failure. No conditional reissue.

A coincidence detector couples to the total spin J of the delivered A and B carriers only, leaving the spectator outside. It writes a hit for J=0. A wide detector writes for J=0 or 1 only, not half-integer J. Its total-spin interaction may be entangling. The detector receives neither counter value nor magazine size as a scalar input. All spin slots, including any rejected and spectator slots, are kept. The counter difference for analysis is A minus B = n−k/2, in calibrated reaction units. A nonzero difference at a hit falsifies perfect selected agreement. Arrival and hit are distinct.

## Registered tests

| Design | Local filters | Storage | Accepted J |
|---|---|---|---|
| ideal | both | passive | 0 |
| bare | neither | passive | 0 |
| wide | both | passive | 0,1 |
| half | both | exchange with probability 1/2 | 0 |
| swap | both | exchange once | 0 |
| undo | both | exchange twice | 0 |

Commission a separate sorted B with k=2. After storage, project the *first* B slot and the spectator onto their singlet, on copies sacrificed before the reunion. The input is the conditional probability s on admitted B. Expect s=1/4, 1/8 and 0 at effective exchange probabilities r=0, 1/2 and 1. Infer r=1−4s. The bare comparator also uses a sorted commissioning copy. Single-spin tomography is maximally mixed in all arms. The two-body calibration is common to every size within a design. Predict held k=4,6,8 without refitting. The unobserved rival leaves the sorted carrier intact whenever each single-spin density is unchanged. It predicts ideal hits for half and swap, including zero at (1,4). A law predicting agreement at *all* physical arrivals fails on any nonzero unequal arrival. A selector on the count difference can imitate some conditional outcomes. It is not excluded by observing agreement alone.

Write D=3^n 2^k. Local admissions in the sorted design have probabilities (2n+1)/3^n and (k+1)/2^k. The ideal hit is 1/D when 2n=k and zero elsewhere. In wide, add 3/D for even k and |2n−k|≤2. In bare, use the independent magnetic multiplicity difference at M=0 and M=1. In the storage model a replacement leaves the other k−1 symmetric slots, giving doubled spin k or k−2 with probabilities 1−r(k−1)/(2k) and r(k−1)/(2k). Thus predict per issue
- at k=2n, [1−r(k−1)/(2k)]/D,
- at k=2n+2, r(k+1)/(2kD),
- elsewhere zero.

In particular at n=1,k=4, expect 0, 5/768, 5/384 and 0 in ideal, half, swap and undo. The swap should open only the negative side of the gap. A positive mismatch, or a gap other than −1 among unequal selected events in either exchange arm, falsifies this rule. Holding A fixed, k=2 and k=4 can both hit under swap. Across sorted passive arrivals all 32 pairings should remain possible. A common nonconstant reading of both local histories should be possible on ideal hits only within the restricted matched set, and impossible across the connected swap graph of observed values. Count isolated unobserved values separately. Every odd k gives zero hits in all six designs.

## Budget, scoring and checks

No free parameters. Use exact rational weights per issued preparation, including both local diversion flags, both admitted but silent, and hit. Report all 192 cells with equality, sign, mismatch and missing fractions. Equal-weight mixture statistics use one issue in each of 32 settings per arm in expectation. Conditioning only on the hits must be labelled. The supplied apparatus consumes one unit of fuel per addition and one per local filtering operation when enabled, one per actual storage swap on admitted B, and one per joint read on two admissions. Each expended unit goes to waste in the degenerate-spin model. Reserve two units at the storage port per issue. No reimbursement for a failed measurement. Return unused reserve, keep discarded constituents and all flags. No reset, transport, preparation or cooling cost may be inferred from this bookkeeping. These are assigned charges, not estimates of a thermodynamic minimum. Include the spin ledger of the spectator. No translational motion or recoil is modeled.

Freeze predict.py, calibration values and forecast.csv before evaluating. Score every forecast exactly via independent coupling paths. Cross-check small cells by raw spin matrices with absolute tolerance 1e−11. Any disagreement or failure of normalization is a failed check. No Monte Carlo error, empirical covariance, independent trials, binomial uncertainty or parameter fit. A calibration error δs would shift all probabilities together with slope −4 times the registered slope in r. No data outside the model. Use Lean and Z3 for support statements with supplied angular momentum rules, and preserve any failed cases. No T/G identifier until reconciled against main.
