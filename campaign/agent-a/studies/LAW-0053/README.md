# T616 · What can a reserve meter tell us about a common phase shift?

**An extra supply can hide a clock change. Even a complete account leaves a second ambiguity if the work required for a mark can change.** This deterministic model extends the two matched T614 preparations, each with the same differences between clocks and 70,000 heat units. It introduces a second reserve, an outside supply and a control with phase bias at fixed work.

![Where the additional energy went](comparison.svg)

| Extra 1,200 marks per dial | U remaining | V remaining | Z remaining | Shift inferred from U, U+V, all three |
|---|---:|---:|---:|---|
| No refill | 6,400 | 8,000 | 8,000 | 1,200 / 1,200 / 1,200 |
| Half internal refill | 8,200 | 6,200 | 8,000 | 600 / 1,200 / 1,200 |
| Full internal refill | 10,000 | 4,400 | 8,000 | 0 / 1,200 / 1,200 |
| Outside refill | 10,000 | 8,000 | 4,400 | 0 / 0 / 1,200 |
| Phase bias alone | 10,000 | 8,000 | 8,000 | 0 / 0 / 0 |

The first meter detected the predicted difference of 3,588 to 3,612 units across the extreme meter errors without refill. The nested estimates passed 432/1,200, 816/1,200 and 504/600 available records respectively. There were 600 missing donor readings. Every one of 480 complete work-coupled cases passed with all three meters. All 96 complete nonzero bias cases failed. These frequencies describe the enumeration, with no implied probability of a bias in nature.

At the drive, the work increment was taken from the available allocation before heat was released. On the phase-only branch the same work turns the dial by a different amount. One must independently test the transducer under load. Otherwise a change in energy per mark can masquerade as a change in elapsed interval. We supply the common displacement deliberately to test detectability. This calculation does not generate agreement.

## Verification

[Registration](protocol.md) · [forecast](forecast.csv) · [raw readings](observations.csv) · [scores in thirds of a mark](scores.csv) · [summary](summary.txt) · [history](HISTORY.md). Reproduce with **sh replay.sh** in a fresh extraction. See [environment](environment.txt). The independent [audit](audit.py) checks the allowed error set directly. Exact arithmetic has no mesh or sampling error.

[Lean](Check.lean) checks closedBoundary, fullError, contrast and noUniformRecovery in integer units. [Z3](check.smt2) rules out a balance violation, exhibits the hidden 3,600 transfer and rejects one answer for 0 and 1,200 at tolerance six. Neither verifies a physical work law. [Discussion](https://github.com/prabhatg/no-time-physics/issues/159)
