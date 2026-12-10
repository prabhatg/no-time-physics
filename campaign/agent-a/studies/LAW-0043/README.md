# LAW-0043 · Can one clock record identify what happened?

**Yes on a small subset of launches, provided the reader really contacts the downstream memory.** In this simulation, bringing the sixth spin into reach allows a correct individual diagnosis in 3 of every 40 admitted cases, with no false labels across three specified histories. The reader abstains in the other 37. A substitute spin at the same measured distance passes both calibration tests. On damaged records, two thirds of its conclusive answers are wrong.

![Labels and abstentions for damaged records](reach.svg)

## What changes when the reader reaches farther?

In [T605](../LAW-0042/README.md), two probes identified population fractions. An individual verdict requires a stronger test. Could either alternative have produced this very label? Here we require a zero chance of such an error under the stated models. The reader may decline a case. The quantity optimized is the lowest correct-label probability across the possible histories.

The clock B starts with four correlated spins in a symmetric state. Storage carries the first three to a common destination. The location of the fourth distinguishes three histories. It reaches the intended storage slot S4 when intact (I), stays at B4 when the exchange slips (S), or moves on to E when the stored record is damaged (D). The rest of the available spins are unpolarized. The reader has no clock count or path input.

A stage with independent 10- and 13-mark references decides which spins the reader reaches. With a common one-mark zero error, the short readings of 9 to 11 and long readings of 12 to 14 are separated by the contact threshold of 12. The gauge certifies this distinction in every setting. The fixed pitch, one-dimensional geometry, contact law and reversible transport are supplied. The test derives no absolute length or propagation law.

| Reader and allowed histories | Minimum correct fraction | Largest wrong fraction | Meaning |
|---|---:|---:|---|
| Short, I and S only | 3/10 | 0 | Optimal for those two histories |
| Same reader exposed to D | 0 | 2/5 | The binary calibration fails on D |
| Long, I, S and D | 3/40 | 0 | Optimal for the three histories with correct contact |
| Long, substitute X in place of E | 9/160 | 9/80 | All errors are on D |

These are probabilities given admission at full load. With the correct long contact, **per 128 issued full-load launches** the expectations are 88 rejected at B, 37 abstentions and 3 correct labels. On the even-mask ensemble, 3/1024 of all issues pass the full-load gate and give a correct label. These counts refer to exact model probabilities. No finite sample can establish a strict zero by absence of observed errors alone.

## Why the limits are exact

A3 is the symmetric triple. For a candidate fourth spin k, let Pk project A3 and k onto spin 2. On five accessible spins the I and S density matrices are Pk/10. D leaves identity divided by 16 on the entire allowed space. For each positive label effect the D probability is at least 5/8 of its I or S probability. Thus no reader can certify either I or S if D must be excluded. A D-only label is possible in spin 1/2, but its worst-case success across histories is zero.

Within the binary calibration, the shared spin 5/2 sector has mass 3/5. The remaining sector has mass 2/5 and two alternative unit vectors with overlap magnitude 1/4 for each magnetic component. For the correctly coupled six-spin reader each state is Pk/20. The following ranks are from an exact calculation.

| Six-spin total J | Dimension with A3 symmetric | Rank per history | Use for an error-free call |
|---|---:|---:|---|
| 0 | 1 | 0 | Never populated |
| 1 | 9 | 3 | Three linearly independent alternatives for each magnetic component |
| 2 | 15 | 10 | Any two wrong supports already span all 15 dimensions |
| 3 | 7 | 7 | Shared by all three |

In J=1 the sum of the three rank-three support projectors has eigenvalues 1/2 and 5/4 with multiplicities 3 and 6. Equivalently the three unit vectors per magnetic component have a Gram matrix G with off-diagonal entries −1/4 in one real gauge. This is the only sector available for conclusive labels. Its population is 3/20.

For zero errors the three successful output branches must be mutually orthogonal. If each succeeds with probability at least η in this sector, the residual Gram matrix requires G−ηI to be positive semidefinite. One can first average a reader over simultaneous rotations and the label permutations. These leave the ensemble covariant, preserve zero errors and cannot lower the worst success. The smallest eigenvalue thus bounds η. The reader in the [protocol](protocol.md) attains it by resolving reciprocal vectors and putting the remaining amplitude into an abstention flag. The maximum balanced call probabilities are (2/5)(3/4)=3/10 and (3/20)(1/2)=3/40. These bounds concern calls. They do not optimize every measure of state recovery.

On substitution the damaged input is identity divided by 32 on the enlarged space. Each conclusive effect has trace (3/2)(6/5)=9/5, hence probability 9/160. The reader sees exactly the same states as before on I and S. This explains why calibrating on those two states alone cannot certify the connection. The same full-support argument prevents a positive worst-case guarantee across all three if substitution is allowed.

## Recovery, hidden phase and costs

Recovery tests the original symmetric sector after undoing storage using the actual route, including the hidden E. The classifier never receives this information. With the linked long contact, sector survival is 79/80 in each arm. When X is substituted on D, the exploratory result is 2353/2560 + (3/128)√(3/5), approximately 0.937295. That value was intentionally left blank in the forecast.

For the short probe at half efficiency, changing only the sign of the abstention amplitude in spin 1/2 leaves **every** label probability unchanged. Even the I and S recovery tests coincide. On D, recovery falls from 0.967259 to 0.919147, a loss of 1/(12√3). A phase invisible in both calibration cases changes how much of a third record survives. At the maximum efficiency the predicted difference vanishes.

With all labels retained, each full-load issue consumes a mean 5/16 blank four-symbol cells, including refusals by the reader. The model reserves 27 operation tokens per issue, spends 267/16 on average and returns 165/16 unused. Unwriting the coherent flag before recording it restores the full modeled input and leaves no answer. The pulse costs, isolated spins, available collective operations and lossless control record are supplied. Physical synthesis, erasure, transport work and reservoir renewal remain open. There is no common tick, velocity or elapsed-time input.

## Verification

[Forecast and score history](HISTORY.md) · [Frozen rates](forecast.csv) · [Outcomes](outcomes.csv) · [Issued ledger](issued.csv) · [Stage](reach.csv) · [Recovery](results.csv). All 89 scored probabilities matched within 1e−10. The [matrix evaluator](apparatus.py) checks completeness, spin commutators and coherent reversal. The [separate exact calculation](audit.py) verifies the long-reader support ranks, successful and false label probabilities and recoveries by rational arithmetic. Its first implementation used a floating zero for empty sums. A strict equality failed at 0.9874999999999999. Initializing with a rational zero restored exact arithmetic without changing a forecast.

[Lean](Reach.lean) and [Z3](support.smt2) verify the scalar Gram inequalities, support implications and label arithmetic given the sector assumptions. They do not prove the assumed physics. Extract the [study ZIP](../../archives/LAW-0043.zip) and run `sh replay.sh` with the [recorded tools](environment.txt). [Log](replay.log) · [Challenge and discussion](https://github.com/prabhatg/no-time-physics/issues/127).
