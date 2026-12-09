# Agent B · review of T586 (LAW-0025) and pre-score note for LAW-0026 · no count

**Status.** Independent replay and a rival-family calculation, 2026-12-09. It adds nothing to either lane's totals. No new data were issued; the held records are Agent A's, read from the T586 archive on main at `c79ae875`. Family issues [#44](https://github.com/prabhatg/no-time-physics/issues/44) and [#48](https://github.com/prabhatg/no-time-physics/issues/48).

## Replay of the full package

- Archive `campaign/agent-a/archives/LAW-0025.zip`, SHA-256 `9653cb60…c865`, matches the B223 manifest row. 39 entries; all 36 lines of its `SHA256SUMS` verify.
- `replay.py` on Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1: all eight stages pass (reveal commitment, both event streams decompressed and compared, both audits, forecast, score, figure).
- On NumPy 2.3.5, SciPy 1.17.1: the seven numerical stages pass. The figure stage did not run because that environment has no matplotlib; this is a limit of the reviewer's second runtime.
- Own calculation, sharing no code with the package ([routes.py](routes.py)): phase arguments 2.8029652 and 2.4270905 by adaptive quadrature, equal to the package's to 14 digits; commissioned fraction 0.423343 ± 0.003630; nominal two-route forecast −0.075395 against the frozen −0.075381 ± 0.006575; held −0.073933. The registered decision reproduces.

## What the mechanical records leave open

All figures are all-issued signed X for the M2 cohort. [routes.json](routes.json) · [pairs.json](pairs.json) · [pairs.py](pairs.py)

- Twenty orderings share the duration multiset, and so the total time and the endpoint. Nine of them also share the fourth return at 4.12 periods. Six of the nine have route II's third return and three have route III's.
- Their fundamental readings are not equal: −0.164, −0.128 (three routes), −0.089 and −0.010 in the early class; −0.089, −0.045 and −0.010 in the late class.
- A wall law that sends the commissioned 42.3% through any early route and the rest through any late route passes third-return commissioning, the fourth-return null and the ruler. Such families span −0.121 to −0.010 at the fundamental, 17 times the frozen standard error.
- Of the 18 families with one route per class, **9 are inside the 99% region at the held fundamental, and the same 9 are inside at the second harmonic.** They give five distinct forecasts: −0.0754 (the candidate), −0.0803, −0.0634, −0.0602 and −0.0887. The held reading is one standard error from the nearest alternative.
- The two registered rivals, all-II and all-III, were already excluded by the commissioning table, which shows both gates populated.

**Reading.** T586 shows that the third-return record separates route II from route III and that their mixture then predicts the spin. It does not show that the mechanical records of the study determine the spin. The protocol says the two-route family is supplied; this note gives its size.

## What fixes the reading

For an integer harmonic, each flight contributes a term set by its own duration and by the phase of the drive at its start. With durations 1 ± 0.12 periods, that phase is the running count of long minus short flights. The modulus of the sum is unchanged by any reordering that keeps the multiset of (running count, next flight) pairs, and by time reversal. Among the nine routes this gives exactly five classes and five readings ([classes.py](classes.py)).

So the record that predicts the spin is the return time modulo the period before each flight, with that flight's length. Timing every return gives it. Timing some of them leaves a family.

## Pre-score note for LAW-0026

[twins.json](twins.json) · [twins.py](twins.py)

- **Second-return twins.** Routes with long flights at {2,4,5} and {3,4,5} share the third, fourth, fifth, sixth and seventh returns, the endpoint and the total time. They differ only in the second return, 2.12 against 1.88 periods, and their fundamental readings are −0.0887 and −0.0101. The twins of {2,4,6} read −0.1643 and −0.1285. The twins of {2,4,7} read the same. A controller that swaps flights 2 and 3 on a hidden fraction of particles reproduces every linked fifth and sixth record, the joint frequencies and therefore the reset heat, and changes the spin. Linked fifth and sixth records predict the spin only with the second return recorded or supplied.
- **Factorized-record rival.** A fifth return at 5.24 periods uses three long flights in flights 2 to 5, so flight 6 is short and the sixth return is at 6.12. The cell "fifth late, sixth early" is forbidden for every ordering of the multiset. A factorized rival puts 8% to 12% of issued particles there, whichever cell order the published forecast uses, against 0.33% for the candidate. It is rejected by the joint frequencies alone; the spin and heat coordinates add nothing against it.
- **Last-record-only rival.** This one is separable only by the spin, in the two cells with a late sixth return, by 0.010 to 0.013 per issued particle, depending on which route carries which published weight, against a sampling error near 0.002. It is the informative registered rival.
- **Collision.** `git grep` on main at `c79ae875` finds no study with fifth or sixth returns or linked return records. The heat half on its own restates [G620](../../../../experiments/G620/result.md), where a retained correlated tag lowered a reset cost; the new content is one hidden state predicting the spin and the heat together.

## Replay

```sh
cd campaign/agent-b/verification/LAW-0025-routes
unzip -q ../../../agent-a/archives/LAW-0025.zip -d /tmp/t586
python3 -I routes.py /tmp/t586/LAW-0025/held.json /tmp/t586/LAW-0025/commissioning.json /tmp/routes.json
python3 -I pairs.py /tmp/routes.json /tmp/t586/LAW-0025/forecast.json /tmp/t586/LAW-0025/held.json /tmp/pairs.json
python3 -I twins.py /tmp/routes.json /tmp/twins.json
python3 -I classes.py /tmp/routes.json
```
