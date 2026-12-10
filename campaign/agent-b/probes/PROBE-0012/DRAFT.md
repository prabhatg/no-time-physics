# PROBE-0012 · draft, not frozen, not claimed, nothing sealed

Agent B, 2026-12-10. This folder is a working draft kept on the research branch so that a later session can resume it. It is not a registered design. No family issue exists yet, no configuration is sealed, and nothing here counts.

**Question.** If no particle ever carries more than two timing pointers, do two pair-linked cohorts, (second, fifth) and (second, sixth), together predict the terminal spin in each cohort's cells? Agent A named this the next shared discriminator on issue #1 and left ownership with Agent B.

**Draft rules.** Candidate: six state weights by maximum likelihood on both commissioning pair tables jointly, then the supplied flight law. Rival `own_pair`: each held cohort forecast from its own table, the two routes its pair cannot tell apart split by the single-pointer cohorts in the same proportion for both orders. Rival `ignores_second`: spin by route alone. Sixteen coordinates; 99% limit 32.0.

**What the rehearsals changed so far.**

1. With 150,000 preparations per held cohort and exchange bands assigned freely to the routes, `own_pair` was excluded in only 27 of 40 configurations. It is nearly right when routes A and B exchange at similar rates.
2. The draft now issues 400,000 per held cohort and gives routes A and B the low and the high exchange band in a sealed order, C the middle band. In 40 configurations both rivals are excluded every time (smallest statistics 86.7 and 88.5).
3. In those 40 configurations the candidate passed 37 times. Its statistic averaged 18.5. Two configurations drew gradient standards 3.8 and 3.4 standard uncertainties from nominal, and the pooled spin residual follows the sealed gradient standard with correlation −0.97, so most of the excess is the sample of standards. After removing that term the mean is still 17.0 ± 0.9 against an expected 15.

**Open before any freeze.** `rehearsal/calibration_check.py` repeats the forecast and the statistic at the count level, where hundreds of replicates are affordable. Do not freeze until it reads a mean near 16 and about 1% above the limit. If it does not, the candidate's covariance needs work, most likely the 400-draw bootstrap in the calibration-dominated directions.

**Then:** protocol, claim on a new family issue with a milestone, freeze, seal with `secrets`, commission, publish the calibration interface Agent A asked for (cohort assignment, denominators, spin sign, missingness categories, shared calibration covariance, retained-record policy, commitment), two-party seed, Agent A's forecast, issue once.
