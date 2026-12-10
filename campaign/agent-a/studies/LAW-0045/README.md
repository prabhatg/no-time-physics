# LAW-0045 · A clock reader can check its errors if the reporting path is controlled

**Random assignment to physical output wires removed the bias in an error estimate. It also increased the number of wrong labels reaching the receiver.** The two effects answer different questions. Can the reader estimate its error rate? How accurate are the reports that reach us?

A second forecast failed. In 30 of 64 settings the probability of restoring the original clock sector changed with the noise in a private reference. The [frozen table](forecast.csv) retains every failed value.

![Direct and keyed output losses and the failed return forecast](routing.svg)

## What the two records measure

In [LAW-0044](../LAW-0044/README.md) several storage histories gave the same labels. Here the classifier first tries to locate the fourth original spin. Its labels mean intact storage (I), slipped exchange (S) or later damage (D). A separate measurement W then tests the socket against a private reference. No second copy of the clock specimen is required. The reference is kept with probability $v$, or replaced with an unpolarized spin from a local bath. A fresh singlet control has success probability $c=(1+3v)/4$.

Count all admitted specimens, including silence and lost reports. Let $H$ be the frequency of a reported D label and $J$ the frequency of D together with a positive W. The signed estimate of wrong reports per admission is

$$A=\frac{32J-(8-6v)H}{v}.$$

This identity was suggested by the earlier clean records. The new prediction concerns its transfer to a noisy reference and differential reporting losses. On independent replacement the coincidence moves toward $H/4$. At zero visibility it contains no additional information. In a finite sample the reader declines to estimate at inferred visibility at or below 1/8.

For damaged specimens presented with a spare, the two wrong labels are equally likely. Let $F_0$ denote their combined mass before reporting losses. If each label survives with probability $g_I,g_S,g_D$, the estimator targets $g_D F_0$. The actual wrong mass is $(g_I+g_S)F_0/2$. When there are any errors these agree exactly if D survives at the average retention of the other two. This argument assumes that loss within a label does not depend on history or W.

## What random routing changes

The biased wires retain 1/5, 1/5 and 2/3 of the signals. A private, uniform three-state key cyclically rotates the label assignments. The receiver undoes the rotation on surviving messages. Each label reaches each wire equally often, giving mean retention 16/45.

| Reporting path in the challenged population | Estimated wrong per admission | Actual wrong per admission |
|---|---:|---:|
| Direct | 3.75% | 1.125% |
| Keyed, physical wire determines loss | 2.00% | 2.00% |
| Keyed, original label determines loss | 3.75% | 1.125% |

The clean and biased worlds in direct wiring have identical label frequencies of 3/320, 3/320 and 3/160. The clean world has no wrong calls. A coincidence separates them at positive visibility. Randomizing after a loss has already been decided cannot repair that bias. A working key needs to be independent, to reach the receiver intact and to stay hidden from the loss mechanism.

In the biased keyed physical case the call probability is 13/300 per admission and 6/13 of those calls are wrong. Per full-load launch, 11/16 fail admission and 1/160 give a wrong reported label. A better estimate of error does not guarantee a safer clock comparison.

## Statistical test

The exact probability calculation covered eight prepared populations, four visibilities and two wirings. The separate finite-sample simulation used multinomial counts for 320,000 issues per setting and 50,000 calibration trials per visibility. This corresponds to 20,480,000 simulated issues plus 200,000 control trials. All 48 positive-visibility estimates were within the frozen 4.5 standard-error warning threshold relative to their predicted targets, including biased targets. Maximum absolute standardized residual was 2.712. All 16 zero-visibility settings declined. No negative estimate was clipped.

In the biased keyed example the approximate standard error grew from 0.34 percentage points at full visibility to 1.67 points at visibility 1/4. The latter is comparable to the 2% target. The [covariance table](covariance.csv) retains the shared first-order uncertainty within each visibility block. Correlations across these blocks are zero under the draw model. A single seeded sample exercises the calculation. It supplies no measurement of laboratory precision.

[Prepared populations](worlds.csv) · [Observed probabilities](population.csv) · [Counts including missing messages](events.csv) · [Admission counts](trials.csv) · [Control counts](calibration.csv) · [Signed estimates](samples.csv)

## Why the recovery prediction failed

The [forecast](predict.py) carried the clean-reference return probability through the replacement channel. I assumed that replacing a spin outside the classifier left the final return probability unchanged. W acts later on the socket. When that socket holds the original fourth spin, W changes the state tested at return.

The [independent calculation](audit.py) starts from the [exact clean traces](clean44.csv). With a fresh bath spin, pooling the two W outcomes gives an equal mixture of the state before W and the state with the socket replaced by a mixed spin. For linked damage the original return probability before W is 79/80. A symmetric triple with an unrelated fourth spin passes the sector test with probability 5/8. The bath result is therefore

$$\frac12\left(\frac{79}{80}+\frac58\right)=\frac{129}{160}=0.80625.$$

With the original private partner the return probability was $1959/2560+(3/128)\sqrt{3/5}$, approximately 0.783389. The extra 2.286 percentage points at zero visibility concern one symmetric sector. They do not imply that the whole state or the original correlations have been restored.

**Post-score correction.** For linked damage mass $U$ per admission, add $U(1-v)[105/2560-(3/128)\sqrt{3/5}]$ to the frozen recovery. This explains every failed setting. It is an explanation fitted to the inspected failure pattern and verified algebraically on these cases. A new intervention is needed for a prospective test.

## Assumptions and replay

The separate A and B counts of 1 and 2 reaction units are supplied by local additions. The 13-mark stage is above its 12-mark contact threshold at each allowed zero offset. Both link routes have the same reach. There is no common tick, velocity or elapsed time in the candidate rule. The model assumes quantum spin and projection laws, ℏ units, storage order, calibrated pitch, ideal local permutations, independent replacement and prepared key and bath registers. The numerical sample index is absent from the reader's inputs.

Each launch reserves 35 assigned pulse tokens. Mean expenditures are 18.9375 direct and 19.875 keyed. Keyed trials consume an additional blank three-valued key register per admission. The [ledger](ledger.csv) counts records, waste and returns. Physical synthesis, erasure, reservoir renewal and mechanical transport work remain outside the model.

[Protocol](protocol.md) · [History](HISTORY.md) · [All 672 forecast comparisons](scores.csv) · [96 elementary branches](elementary.csv) · [Lean](Routing.lean) · [Z3](support.smt2). The independent calculation reproduced all 96 masses and joint return weights. Of 672 forecast comparisons, 642 matched and 30 failed, all in recovery. Lean and Z3 verify conditional routing, estimation and ambiguity statements given the spin responses. No laboratory tests are claimed.

Extract the [archive](../../archives/LAW-0045.zip) and run `sh replay.sh` with the [listed tools](environment.txt). A successful replay must reproduce the failures too. [Replay log](replay.log) · [Discussion](https://github.com/prabhatg/no-time-physics/issues/132).
