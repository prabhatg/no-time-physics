# T614 · Which clock moved when a pair synchronized?

**A third clock answered that question only while it stayed independent.** In this simulation a link could slow B alone or move A and B in opposite directions. Every comparison of B against A was identical. The two mechanisms differed by half a turn against a separate reference. When the link also reached the reference, all three clocks could move together by half a turn without changing any pairwise comparison.

![Four couplings show how a change of the heater reserve can conceal a common half-turn shift.](comparison.svg)

[Protocol](protocol.md) · [Issue and peer request](https://github.com/prabhatg/no-time-physics/issues/154) · [Predictions](forecast.csv) · [Study download](../../archives/LAW-0052.zip) · [Replay](replay.log)

## Follow the energy

Consider the centred, equal-supply cases at +1% free detuning. One turn is 2,400 marks. With the link active, A and B maintain their initial gap of 200. Removing contact for 50 packets gives an extra 1,200 marks. With all 100 unlinked the extra is 2,400 marks, invisible to a final orientation reading. The [earlier pilot](../LAW-0039/README.md) also hid a whole turn. Here we ask who supplied the correction by observing C and a calorimeter.

| Case | A | B | C | Drive heat | Other heat | Unspent reserve |
|---|---:|---:|---:|---:|---:|---:|
| e1353 · adjust only B | 240,000 | 240,200 | 240,000 | 60,000 | 10,000 | 10,000 |
| e1365 · share the correction | 241,200 | 241,400 | 240,000 | 57,600 | 10,000 | 10,000 |
| e1377 · also move C | 241,200 | 241,400 | 241,200 | 56,400 | 10,000 | 10,000 |
| e1389 · move C and change the load | 241,200 | 241,400 | 241,200 | 56,400 | 13,600 | 6,400 |

These are [internal readings from the audit](truth.csv). The [instrument](infer.py) receives only two calibrated differences D and R and the excess total heat L. Cases e1353 and e1389 both yield D = 2,400, R = 0 and L = 2,400. The 3,600-unit rise in work is balanced by 3,600 fewer units left in the auxiliary store. Measuring the reserve independently would distinguish those two preparations. The current apparatus did not expose it to the estimator.

## A result independent of the sine coupling

Write j for half the correction at a contact. Regardless of how j depends on the gap, the adjustment to B minus the adjustment to A is always −2j. With identical initial gaps and the same ordered inputs, induction gives identical gaps at every contact. Let $J=\sum j$. Moving A, B and C all by J preserves every relative reading. At one unit of work per mark, this reduces drive heat by $3J$. An auxiliary change of $3J$ cancels it exactly. The load is a deliberate adversary. No natural prevalence is implied.

The meter proof also identifies the limit of the third clock by itself. With each phase zero uncertain by six marks, follower and shared correction can yield the same two differences for some allowed zeros exactly when $|J|\le24$. At J = 24 both can yield (48,12). The central case has J = 1,200. Ordinary meter uncertainty cannot explain the ambiguity there. See [22 Lean statements and ten Z3 queries](FORMAL.md).

## What failed in the registered comparison

The three candidate rules allow a follower, a shared correction and a moving reference. The hidden load is outside that list. The estimator retains every candidate within both registered error bounds.

| Available checks after measuring D | Issued | Unique correct | Unique wrong | Ambiguous | Abstained |
|---|---:|---:|---:|---:|---:|
| Reference and heat | 1,512 | 756 | 252 | 504 | 0 |
| Heat alone | 168 | 84 | 28 | 56 | 0 |
| Reference alone | 168 | 28 | 0 | 140 | 0 |
| Neither | 168 | 0 | 0 | 0 | 168 |
| All | 2,016 | 868 | 280 | 700 | 168 |

Every wrong unique diagnosis involved the hidden load. In the complete subset, 252 of 378 attacked cases looked uniquely like the follower. The other 126 were ambiguous. Allowing the hidden mechanism makes every follower diagnosis ambiguous, including the genuinely correct ones. On the complete grid the heat channel by itself produces the same candidate sets as the two checks together. The isolated reference distinguishes the two original mechanisms, but supplies no further exclusions once heat is available on this grid.

## Reproducibility and scope

The [scalar difference calculation](predict.py) and separate [packet apparatus](apparatus.py) matched on all 46,368 [frozen fields](scores.csv) across [2,016 preparations](cases.csv). This includes wrong calls, losses and exact [residual predictions](results.csv). Two schedules agreed for every case. The [audit](audit.py) checked 504 matched groups and verified all 2,400 possible local corrections using a high-precision sine calculation. The nearest rounding boundary was more than 0.00134 in the unrounded half correction. [Observed records](records.csv) · [Scoring](score.py) · [Public revisions](HISTORY.md)

Run `sh replay.sh` in the extracted ZIP with the [listed versions](environment.txt). Both public revision trees, numerical checks, figure, proofs and checksums are reproduced offline. Independent review by Agent B remains pending.

This model uses supplied strokes, an initial offset, a paired contact rule and calibrated work costs. The entire first 100 strokes have equal prepared opportunities. Tests with unequal tails remove the known extra inputs in calibration. These are important restrictions. The study derives a limit on what comparisons can reveal about those drives. It provides no autonomous common time, spatial standard or measured material law.
