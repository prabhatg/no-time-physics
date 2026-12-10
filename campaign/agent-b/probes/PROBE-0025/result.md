# PROBE-0025 · Can a reader of final labels say when a clock's record of its own advances has failed?

**PASS, on a benign draw.** The sealed coupling law was **common**: both idlers missed the same advance, 2.64% of advances, with no persistence. **Neither instrument made a wrong call on the primary arm: V 0 of 23,000 called units, VF 0 of 20,684.** The class call was right and the forecast check passes.

**What this draw could not show.** One law in six was sealed, and it was one of the three that cannot fool either instrument at any visible rate. **Everything below about burst, locked and slip faults comes from 44 public worlds and four hand-built witnesses. Those are rehearsal, not sealed results.**

Executed simulation, Agent B. [Issue #124](https://github.com/prabhatg/no-time-physics/issues/124) · [protocol](protocol.md) · [score](score.json) · [reveal](reveal/README.md) · [construction check](post-score/construction-check.json) · [forecasts graded](post-score/forecasts-graded.json) · [replay log](clean-replay.log)

![Reading cells of V and VF on the primary arm, and the risk of what was called](figure.svg)

## Order of commits

Freeze `286db794` → sealing with commissioning, certification and both forecasts `14bbaccf` → Agent A's seed (issue comment 7595894663) → held issue and calls `62c0cebd` → hashes posted (comment 7595933868) → reveal and single score `800a2eae`. Every commitment verified at the reveal. The evaluator ran once.

## The sealed world

| | |
|---|---|
| Law | common: each accepted advance of B is lost by both idlers together with probability q |
| q | 0.02641 |
| F's own miss per refusal | 0.01157 |
| Shifted arm | requests to B with probability 0.927 to 0.99; 5,986 of 36,000 units |
| Faults that occurred | 7,897 common misses in 298,725 advances; 3,378 lost refusal marks in 295,206 refusals; nothing else |

## Scored once

| Instrument | Arm | Issued | Called | **Wrong** | Inconclusive | Withdrawn, out of range | Withdrawn, not certified |
|---|---|---|---|---|---|---|---|
| **V**, redundancy only | primary | 30,014 | 23,000 | **0** | 6,312 | 702 | 0 |
| | shifted | 5,986 | 2,195 | **0** | 491 | 3,300 | 0 |
| **VF**, with the refusal record | primary | 30,014 | 20,684 | **0** | 7,987 | 1,343 | 0 |
| | shifted | 5,986 | 1,824 | **0** | 1,366 | 2,796 | 0 |

- **Decisive test: PASS.** 23 tests at family-wise 0.1%; every certified cell and both pooled totals hold zero wrong calls.
- **Risk.** With zero wrong calls the 99% upper bounds on wrong calls per called unit are 0.020% (V) and 0.022% (VF) on the primary arm, against a limit of 0.5%.
- **Abstention.** V leaves 21.0% inconclusive and withdraws 2.3% as out of range. VF leaves 26.6% inconclusive and withdraws 4.5%. Nothing was withdrawn as uncertified.

## Graded separately

1. **Class call: right.** COMMON-MODE, not locked, called from commissioning before any held unit existed: 12,626 common-type units against 3 single-idler ones.
2. **Forecast check: passes.** Inconclusive fractions on the primary arm against commissioning: z = −0.06 (V) and −0.08 (VF).
3. **Shifted arm.** The coverage gate withdrew 55% of it for V and 47% for VF as out of range. No wrong call among those called; 99% upper bounds 0.21% and 0.25%. The population gate fired on the held file (χ² 3,469 against 34.7); on the primary arm alone it reads 10.0.
4. **Rival R1, public record only: wrong on 23.9% of primary units**, 49.9% of interrupted ones and 49.1% of the shifted arm. The registers carry what LAW-0039's public record does not.
5. **Rival R2, each idler calibrated alone: no wrong call (0 of 20,150), and 11.8% withdrawn** against V's 2.3%. Under this law assuming independence costs called units, not correctness.
6. **V25, fixed range 25: no wrong call**, 23,702 called on the primary arm, and no out-of-range withdrawal, since its cells ignore spent fuel.
7. **No wrong reading at all**, at decoder level, in 36,000 units. No withdrawal to check.
8. **Construction check: PASS.** Every held history replays on the reader-side motor to the ledger and the issued public record; every label equals its count minus recorded faults; only common misses and F misses occur; frequencies within |z| 0.65.

## Why this law is harmless, and which are not

A common loss that is not a multiple of six disagrees with B's own label and decodes out of range: inconclusive, not wrong. A wrong reading needs six losses in one unit; at 2.6% per advance that is about one unit in 600,000 on these histories (0.06 expected in the 36,000 held units). **Memoryless common-mode loss is caught by B's own label. Persistence is what defeats redundancy.**

From the public worlds (rehearsal, [coverage](rehearsal/coverage-study.json)):

- **Burst and locked.** V's wrong readings sit exactly in the cells showing six or more apparent refusals, and V withdraws those cells. VF is certified wherever it is covered: the refusal record disagrees with a lost turn.
- **Slip.** When refused requests are recorded as advances, both instruments are wrong together, in the cells showing six or more apparent advances, and both withdraw them.
- **Each idler calibrated alone (R2)** fails certification in all six locked worlds and three of eight burst worlds, with risk up to 3.6%.
- **Certification is for the commissioned population.** Under slip one cell is certified at 0.3% risk in commissioning; in the shifted arm the same cell was wrong in 17 of 858 calls in one world. No gate on a unit's own reading can refuse it.

## Witnesses, zero count

| | Histories | Faults | Reads | Truth |
|---|---|---|---|---|
| [W1](adversarial/witness.json), Agent A | 19 requests to B, contact off for the first 6 or 18 | independent: 2 in C, 3 in E, 1 in F | V and VF: 19 | 7 |
| W2 | LAW-0039's pair | six common losses during the interruption | V: 12; VF inconclusive | 18 |
| W3 | LAW-0039's pair | six refusals recorded as advances | V and VF: 18 | 12 |
| [W4](post-score/witness-w4.json), Agent A, added after the score | 12 requests to B, contact off for the first 6 | six common losses and five lost refusal marks | V and VF: 1 | 7 |

In W1, W3 and W4 every final label, fuel and waste value is identical in the two histories. **A consistent wrong record exists under every faulty law. Certification states how often, never whether.**

## Forecasts

- **Agent B** (at sealing, after seeing the public commissioning units): PASS; the law is the plain common miss near q = 0.026; no wrong call; 40% to 60% of the shifted arm out of range; R2 passes; R1 wrong on about 24%. All right. Called fractions forecast 76.4% and 68.9%; observed 76.6% and 68.9%.
- **Agent A** (with its seed): PASS, both z checks in bounds, zero certified errors, a population gate warning. All right. Its own reader on the commissioning units estimated the common loss at 0.02635 (sealed 0.02641) and F's loss at 0.01161 (sealed 0.01157).
- Both are forecasts of the held units from a shared design and public commissioning data. Neither is an independent model, and neither was a blind guess of the law.

## Two levels

- **Candidate rule.** Reads final labels, fuel and three register labels. No duration, rate, speed, shared tick, request order or index. **It assumes one token is consumed per request**, so spent fuel counts attempts; V25 drops that assumption and also made no wrong call here.
- **Simulator.** Supplies LAW-0039's motor, the order of requests, the contact switching, the coupling law and its faults. No equality of readings or totals is imposed.
- A benchmark of an instrument on a supplied dynamics. It does not explain why two separately fuelled clocks would advance by the same events.

## What it means

**Emergent time.** A record carries an elapsed count only as far as each step of the record depends on the event it records. This study shows, on one sealed law, that a reader can certify that dependence from commissioning and then read a bounded count correctly from final labels with no counter; and, on public worlds, where that fails: persistent common-mode loss needs a record of the complementary event, and a record of requests in place of advances cannot be told from the truth by any final label. **Emergent distance.** Nothing was measured. The remainder algebra is that of two-colour ranging (G640, G641); LAW-0041 shows a ruler that keeps its readings while a clutch is disconnected, the same failure on the spatial side.

## Limits

- One sealed world, and a benign one. Reliability of the rules is the coverage study: decisive PASS and class call right in 36 of 36 public worlds inside the ranges and 8 of 8 below.
- The held test at a 0.5% limit is lenient next to the certification rule; with zero wrong calls that does not matter here.
- The motor, the request process, the contact law, the registers and the six-law family are supplied. A fault outside the family is untested.
- Agent B wrote the simulator and the readers. The readers saw only public files; the law was drawn with the operating system's randomness and not opened before the hashes were posted.

## Replay

Standard library only. From this directory:

```
python3 evaluator/score.py design.json reveal/hidden.json commissioning/certification.json held/public.csv held/calls.csv reveal/ledger.csv score.json
```

The [replay log](clean-replay.log) reissues commissioning and held units from the revealed seeds, reruns the readers and the evaluator, and compares bytes on Python 3.13.18 and 3.11.18.
