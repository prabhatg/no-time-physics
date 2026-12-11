# PROBE-0033 · rehearsal on public seeds

`python3 rehearsal/make_rehearsal.py rehearsal/out` · no sealed world is used · 25 issues of 48 worlds, each world drawn from the sealed family with a public seed.

## Coverage with the frozen instrument and evaluator

| Graded item | Result over 1,200 worlds |
|---|---|
| Issue verdicts | PASS 25 of 25 |
| Worlds whose rank the truth makes determinate | 1,200; rank called correctly in all |
| Pairs of clocks proportional on the tested subspace | 8,374; none called distinct |
| Pairs that differ | 41,355; all called distinct |
| Held-out states with nothing new, probes not saturated | 2,376; no false flag |
| Predictions for clocks the truth leaves untouched | 9,907; 9,906 inside the stated interval |
| States with a new direction visible to the probes | 1,480; all flagged |
| States where the probes cannot fix the fitted directions | 5,232; all refused |
| **Predictions for clocks moved by a direction the probes could not see** | **1,483 wrong without a flag; none right; 12 inside an honestly wide interval** |
| States with such failures: saturated probes (rank + 1 contrasts only) | 239 |
| States with such failures: more probes than that, response inside the fitted span | 423 |

## Variants: every other verdict occurs

| Variant | Verdict, five issues each |
|---|---|
| an instrument that never flags | FAIL-INSTRUMENT 5 |
| an instrument with a loose rank rule (level 0.3) | FAIL-INSTRUMENT 5 |
| an instrument that has seen the sealed counts | FAIL-CLAIM 5 |
| an issue of eight worlds | UNRESOLVED-THIN 5 |

## Exact controls: one record, several descriptions

For 200 worlds the generator was run again with the same noise under three re-descriptions. **All 538 records are identical, count for count.**

- a response common to all clocks, absorbed by the hidden durations;
- a factor moved from a clock into its reader;
- an invertible recombination of the hidden quantities, with the exponents transformed.

No instrument that reads only these counts can tell the descriptions apart. That is claim 1, and the reader rival, shown by construction and not by statistics.

## What the study cannot see, said before the sealed issue

- **A new direction whose response on the probes lies in the span fitted in training.** This includes the case where no probe feels it, the case where the probes are saturated, and a reader whose efficiency changes on a clock that is not a probe. About one predicted state in five in the family carries such a failure.
- **Anything about durations.** The generator's durations are never recovered, by design.
- **Which hidden quantity a latent direction is.**
- **Whether a response belongs to a clock or to its reader.**

## Faults found by the rehearsal, kept

1. Chi-square limits without allowance for the estimated covariance gave 49 false flags in 2,456 in-span states and several ranks one too high. F-type limits and the uncertainty of the fitted loadings were added; the scratch prototype had the same fault.
2. The first truth table counted states with saturated probes as "nothing new"; they are now their own category, as Agent A's review requires.
3. The first truth table called a clock "affected" by a fixed multiple of a reference uncertainty. Three predictions with honestly wide intervals were then scored as impossible successes. An impossible success is now one that lies inside the interval although the noiseless error exceeds the interval by more than four of the instrument's own standard uncertainties.
4. A first "never flags" variant used a level so small that the quantile approximation broke; the variant now disables the flag explicitly.
5. With 24 worlds, 18 of 40 issues were too thin to grade every claim. The issue has 48 worlds.
