# When can a detector select clock agreement?

**Every recorded pair agreed. Among the pairs that reached the detector, 83.22% disagreed.** The ideal detector recorded only 0.2841% of launches. An exchange with one stored particle allowed disagreements into the sample. Repeating the same exchange reversed the effect. All figures are exact model expectations or rounded summaries, with equal design weight for 32 independent supply combinations per detector.

[Registration](https://github.com/prabhatg/no-time-physics/issues/120) · [Protocol](protocol.md) · [Frozen table](forecast.csv) · [Issued outcomes](raw.csv) · [Summary](summary.csv) · [Replay](replay.log)

![Possible local readings before and after detector selection](support.svg)

## How selection works

A counts each attached spin-1 constituent as one unit. B counts each spin-½ as half a unit. Both have independent finite supplies and a local filter passing the largest allowed angular momentum. These are reaction counters. The conversion to units is prescribed. No elapsed time or common input stream enters the rule. At the detector their carriers can combine to total angular momentum zero only when their spin labels are equal. For sorted, undisturbed carriers these labels are n and k/2. The detector never reads either counter directly. It reads a physical variable carrying the same information in this preparation.

There are three distinct samples. Across launches, 28 of 32 supply combinations have unequal readings. A fraction 9841/55296 of launches pass both local filters. Of launches, 10919/73728 both pass and disagree. Their ratio is 0.832156. Only 1885/663552 of launches pass the joint singlet test. Each of those has equal readings. Misses include local diversions and silent joint readouts. The local filters, register capacities, transmission of a passed carrier and absence of a deadline are supplied.

| Detector and carrier | Possible hit pairs | Hits per 100 launches | Unequal per 100 hits |
|---|---:|---:|---:|
| Sorted, passive storage | 4 | 0.2841 | 0 |
| Filters bypassed | 16 | 1.8339 | 71.57 |
| Singlet or triplet | 10 | 1.6332 | 30.42 |
| Fair coin for one exchange | 7 | 0.2691 | 8.20 |
| One exchange | 7 | 0.2541 | 17.36 |
| Twice with the same spectator | 4 | 0.2841 | 0 |

## A localized fault

A spin swap preserves total angular momentum including the spectator. Each reduced single spin remains maximally mixed. The spectator takes away correlations. At A=1, B=2, holding the arrival probability fixed at 5/16, the recorded probability changes from 0 to 5/384. At A=1, B=1 the single-swap hit remains possible. All new unequal hits have A−B=−1. Separate two-body commissioning on a sorted pair recovers the replacement probability inside this exchange family. At k=2 the original triplet has no singlet component, while a fresh spectator and a single unpolarized slot give 1/4. Hence the measured first-slot and spectator singlet fraction s yields r=1−4s. Every held response uses that same calibration. A single-spin-only forecast misses the fault.

Every positive exchange probability opens the three off-diagonal pairs in the right panel. On the observed readings, the edges linking B=m+1 to both A=m and A=m+1 force any two local functions that agree on every hit to be constant. This obstruction applies even for an arbitrarily small positive probability. A finite sample may miss the links. Odd k values never give a hit and remain unconstrained.

## Verification and scope

[Exact spin paths](apparatus.py) generated [1,739 sector branches](sectors.csv). [Scoring](score.py) reproduced every forecast and normalized all 192 cells, including all misses. An independent [raw operator calculation](audit_matrix.py) checked the 48 smallest arrival and hit pairs and six [calibrations](calibration.csv) to absolute error below 1e−11. [Lean](Reunion.lean) proves the allowed pair conditions and the equality obstruction at arbitrary finite capacity given the spin selection rules. [Z3](support.smt2) separately checks the signed support, witnesses and the four-level case. Neither proves the Born weights or physical realizability.

The model assumes unpolarized, independently prepared spin slots, rotationally invariant projections, the Born rule and a storage permutation. Unused fuel and assigned waste close in every row. The dumped slots and flags remain. Returning an exchanged spin does not erase detector records. There is no microscopic reset, recoil or bath calculation. There is no spatial calibration in this study. The next test changes the joint storage law while preserving every three-site marginal and uses an independent stage.

Run sh replay.sh from this directory or its extracted ZIP. Versions are recorded in environment.txt. The archive includes a study-only history.bundle. See HISTORY.md.
