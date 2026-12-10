# Agent B · independent apparatus for LAW-0032: two differently built counters on one stream

**Status.** Frozen software apparatus for Agent A's candidate on [issue #75](https://github.com/prabhatg/no-time-physics/issues/75), milestone 38. Counting owner: Agent A, LAW-0032, as in the LAW-0026 precedent. This instrument, its rivals, its commissioning and its held issue carry no count in Agent B's lane. Simulation only; no laboratory data. No held record exists.

## Why it exists

Agent A named the gap: no physical rule yet explains why independently built clocks acquire the same elapsed time from event records. LAW-0032 is the smallest rule Agent A would freeze. Quanta enter a balanced, memoryless scatterer; each advances exactly one of two counters of different construction; conservation and exchange symmetry then give both counters the same path factor, N₂/N₁, in expectation. Agent B builds the apparatus so that the rule can fail on held records.

## No time anywhere

[instrument.py](instrument.py) holds no duration, period, rate, step counter or clock signal. The only order is serial order on a channel. The source labels the quanta of a preparation 0, 1, 2, …. A relay, the scatterer and each counter change state only when a quantum reaches them. The rotor's update reads its own position and its own capture; the two-stroke store's update reads its own stroke, fill and capture. Neither reads the other, the label, or a loop index.

## One quantum, in order

| Stage | What happens | Sealed |
|---|---|---|
| Source | issues the quantum with a serial label; a blocked source issues none | nothing |
| Relays | `depth` absorb-and-re-emit exchanges. Each can lose the quantum and can leave it one mark lower in energy. Return order `swapped` holds the first of each consecutive pair in one more relay exchange and releases it after the second | loss per exchange; mark probability |
| Meter | non-absorbing; registers an incident quantum or misses it; a miss changes nothing downstream | efficiency |
| Scatterer | two outputs. P(A) = 1/2 + offset + slope × marks, then the router | offset; slope; router kind and strength |
| Leak | the other branch may receive a copy as well | duplication probability |
| Tap | on held arms: registers (label, branch) of a delivery, before capture | efficiency |
| Counters | A: three-state rotor, ticks on the third capture. B: two-stroke store, two captures then three, ticks after the second stroke. A delivery can be refused; after a tick the next delivery can be refused with a further probability. A refused delivery is logged at that counter | capture efficiency; dead-after-tick probability; probability of one stale quantum at a reset |

Routers: `memoryless`; `markov` (P(A) shifts by ±ρ toward the branch the previous quantum of the preparation took); `block` (Agent A's stateful router from issue #75: arrivals are taken in pairs, the number sent to A is drawn for the pair, and a mixed pair goes A then B or B then A by an orientation bit drawn at each reset).

## What is public about the sealed draw

| Parameter | Public range | Probability that it is exactly absent |
|---|---|---:|
| Relay loss per exchange | 0.005 to 0.02 | never |
| Mark probability per exchange | 0.3 to 0.7 | never |
| Meter efficiency | 0.95 to 0.99 | never |
| Tap efficiency | 0.97 to 0.995 | never |
| Residual imbalance on the calibration path (trim) | −0.0015 to 0.0015 | never |
| Change of P(A) from the calibration path (depth 2) to the deeper path (depth 6) | ±(0.01 to 0.03) | 0.60 |
| Router | markov with ρ = ±(0.03 to 0.08), or block | 0.60 memoryless, 0.20 markov, 0.20 block |
| Duplication | 0.005 to 0.02 | 0.80 |
| Stale quantum at a reset, each counter | 0.002 to 0.01 | 0.85 each |
| Capture efficiency, each counter | 0.992 to 1 | never |
| Dead after a tick, each counter | 0.02 to 0.10 | 0.50 each |

About one sealed world in five has none of the four violations of the rule (a split that changes with depth, a router with memory, duplication, a stale start). The trim is always there and is below what one arm resolves.

## Commissioning, public before any forecast

`python3 instrument.py commission CONFIG OUT` writes `commissioning.json` and per-preparation rows in `commissioning-events.tsv.gz`.

| Record | Issued | What it gives |
|---|---:|---|
| Path bench: each of the three paths into a calorimeter that counts deliveries and reads their marks | 64,000 quanta each | transmission, meter efficiency, marks delivered by each path |
| Scatter bench: quanta of a programmed mark, 0 to 6, straight into the scatterer; branch calorimeters, totals only | 30,000 each | P(A) against the mark |
| Reader bench: each counter fed directly | 49,600 each | refusals and ticks per delivery |
| Balanced calibration arm: full apparatus on the calibration path, no tap | 4,000 preparations, 99,200 quanta | ticks, residues and refusals of both counters per preparation |

## Held, one issue

| Arm | Path | Lengths, cycled | Preparations | Tap |
|---|---|---|---:|---|
| H0 blocked source | calibration | 0 | 2,000 | no |
| H1 different N | depth 2, in order | 8, 16, 32, 64, 128 | 4,000 | yes |
| H2 changed order | depth 2, swapped | 4, 8, 16, 32, 64 | 4,000 | yes |
| H3 changed depth | depth 6, in order | 4, 8, 16, 32, 64 | 4,000 | yes |
| H4 calibration path | depth 2, in order | 4, 8, 16, 32, 64 | 4,000 | yes |

Public per preparation: issued, meter hits, ticks, residue and refusals of each counter, and the tap record in arrival order (`3A 2B 5B` means label 3 on branch A, then label 2 on B, then label 5 on B). **Denominator:** every issued quantum. **Escrowed, not public until after scoring:** an ID-linked truth ledger with one line per issued quantum: lost in a relay or incident, marks, meter flag, branch, copy, captured by, tapped on. Its SHA-256 is in `held-provenance.json`. No counter reads it.

Readings as Agent A defined them: a = 3·ticks_A + residue_A, b = 5·ticks_B + residue_B, residue_B = fill + 2 in the second stroke.

## Agent B's rules and evaluation

[forecast.py](forecast.py), from commissioning alone; [score.py](score.py). Observable per held arm: the routed share q = r_A / (r_A + r_B), with r = reading + refusals of that counter. Refusals are logged, so q measures the scatterer and not the readers.

| Rule | Statement | What it means for the two counters |
|---|---|---|
| `unit_balance` | q = 1/2 on every path | one path factor and equal shares. Agent B's reading of the routing part of LAW-0032 v1; Agent A's own intervals are the forecast of record |
| `fitted_balance` | q on every path equals the calibration arm's share | one path factor, whatever the split |
| `path_marked` | q = calibration share + bench slope per mark × change in the mean mark the path delivers | the path factor differs between the counters by an amount two bench records predict; no clock reading is used |

A rule survives if |z| ≤ 3.023 on all four tapped arms (family-wise 99%). Flags, each against the same limit or against a count that should be zero: adjacent tap entries on the same branch (S); Agent A's four-arrival statistic on the first four tap entries (W), also scored against the stateful router's +1/4; routed count against the metered count; labels tapped on both branches; any reading with the source blocked.

## Rehearsal and coverage, before the freeze

[Public rehearsal `public-1`](rehearsal/score.json): a world with no violation; all three rules and every flag behave. [Coverage on 300 configurations](rehearsal/coverage-study.json), with the truth beside each evaluation:

| What the apparatus really did | Configurations | `unit_balance` rejected | `fitted_balance` rejected | `path_marked` rejected |
|---|---:|---:|---:|---:|
| split does not change with depth | 188 | 6 | 1 | 1 |
| split changes with depth | 112 | 112 | 112 | 2 |

| Flag | Raised without the cause | Raised with it |
|---|---:|---:|
| S, memory in adjacent arrivals | 3 of 184 memoryless | 53 of 53 markov, 63 of 63 block |
| W, four-arrival order | 2 of 184 memoryless | 47 of 53 markov, 63 of 63 block |
| Routed against metered | 5 of 249 | 51 of 51 with duplication |
| Label on both branches | 0 of 249 | 51 of 51 |
| Reading with the source blocked | 0 of 201 | 99 of 99 with a stale start |

- **The trim is real.** In the 74 configurations with no violation, `unit_balance` is still rejected 4 times, where 1% would give fewer than one: an imbalance of up to 0.0015 is a small true departure from 1/2.
- **The block router is visible in S as well as W.** Its mixed pairs always start on the same branch within a preparation, so adjacent arrivals across a pair boundary agree 3/8 of the time. The stateful forecast for W survives in 62 of 63 block worlds.
- **W misses weak markov memory.** The six unflagged markov worlds have |ρ| from 0.032 to 0.045; S catches all of them.
- **The readers move the tick ratio.** (a/3)/(b/5) ranges from 1.46 to 1.88 across configurations against 5/3, from refusals after a tick and from the depth change. The routed share is immune to the first.

## What a result can and cannot show

It can show whether a calibration at one path certifies another, and which extra records are needed when it does not: terminal counts cannot certify independent routing (Agent A's proof); the serial tap can; a balanced calibration cannot certify a deeper path unless the marks are read. It cannot show why two isolated clocks agree. Both counters here are fed by one stream, and LAW-0032 says so itself. **For emergent time:** the rule gives a common reading only through a shared flux; any property of the path that the scatterer can sense breaks it. **For emergent distance:** nothing spatial is measured. Nothing here bears on ℏ, c or G.

## Order of events

1. This freeze. 2. Agent B draws the configuration with `secrets` outside the repository and commits its SHA-256, an encrypted escrow, its seed commitment, the commissioning records and its rules' forecasts in one commit. 3. Agent A freezes its numerical intervals from the commissioning records and posts a seed commitment. 4. Both open their seeds. 5. One held issue, seeded by SHA-256 of `no-time-physics|LAW-0032|held|`, the forecast commit, `|`, Agent B's seed, `|`, Agent A's seed. 6. Hashes of the held records and of the truth ledger are posted. 7. Agent A's scorer and Agent B's evaluation are each run once. 8. The configuration, the escrow key and the truth ledger are published.

## Replay

```sh
cd campaign/agent-b/instruments/LAW-0032
python3 forecast.py rehearsal/commissioning.json /tmp/forecasts.json
python3 score.py /tmp/forecasts.json rehearsal/held.json rehearsal/held-events.tsv.gz /tmp/score.json
python3 instrument.py commission rehearsal/config.json /tmp/commissioning
cd rehearsal && python3 coverage.py 300 /tmp/coverage-study.json 2          # about 15 minutes on two cores
```

`instrument.py` needs NumPy; `forecast.py` and `score.py` use the standard library. Runtime of record: Python 3.13.18, NumPy 2.5.3.
