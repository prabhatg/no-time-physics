# B138–B157 · What was issued and what was measured

The run has **100 experiment identifiers**. Each table below uses its own counting unit. Multiple channels can share a preparation, two forecasts can use the same detector record, and an exact ensemble mean can require thousands of weighted branches. A pooled success percentage or statistical sample size across these tables has no physical interpretation.

## Enumerated simulator configurations

Each row in this table counts one configuration of one registered experiment. The missed and exhausted columns contain all issued cases without a numerical reading. A returned configuration can yield several channel scores or an exact ensemble expectation. Counts in grouped rows apply **to each batch**.

| Batch | Issued | Returned | Missed | Exhausted | Scored channel rows | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| B138 | 180 | 60 | 60 | 60 | 156 | Up to six readings share one returned configuration. T370 passed all channels on 4/12 returns and 4/36 issues. |
| B139 | 180 | 60 | 60 | 60 | 84 | Single- and two-channel measurements share the imposed telemetry controls. |
| B140 | 180 | 60 | 60 | 60 | 96 | Scores of the phase, energy or span on one trial share the preparation. |
| B141–B144 | 40 | 30 | 5 | 5 | 30 | Per batch, 25 returned held-out cases and five returned calibration/control cases. |
| B145 | 45 | 30 | 10 | 5 | 30 | Five prospective capacity addenda isolate exhaustion after five earlier capacity rows also missed return. Both rounds stay in the count. |
| B146–B147 | 40 | 30 | 5 | 5 | 30 | Each returned row is a deterministic expectation or material reading, with positive and null controls. |
| B154–B156 | 35 | 35 | 0 | 0 | 35 | Five metrics on prescribed families of seven geometry cases. The seven T411 co-propagating clock readings are identically silent under both rules. |
| B157 initial protocols | 45 | 35 | 5 | 5 | 35 | T418/T419 report the same optical-return versus atomic-phase comparison in two unit conventions. G480/G482 reuse identical marked-span readings with distinct rival predictions. G481 separately compares paired arms. |
| B157 prospective T419 and G482 extensions | 18 | 14 | 2 | 2 | 14 | T419 issues nine paired comparisons of atomic dwell and immediate retrigger. G482 issues nine elastic-span preparations under a time-dependent tide. |

Some protocols deliberately inherit a control or one branch. T371 adds a resolved clock branch to the earlier T370 preparation, and T373 changes the offset history and refocusing sequence tested in T372. T381 and T382 share a complex amplitude but read its modulus and signed imaginary part. G446 and G447 share the support force, while G447 also applies a pressure load and reads the tip. G455 and G457 use the same ruler on different interventions, with G457 changing specimen compliance and hopping slope together.

## Deterministic detector readouts

Each profile setting issued 4,096 simulated detector slots. The return masks and quantile allocations are deterministic. The counts check conditional measurement and preserve every issue. They provide no binomial sampling uncertainty. An accepted denominator includes positive and accepted-negative detections and excludes vetoes. Each primary batch gives eight scored case settings per experiment.

| Cohort | Scored case settings | Profile settings | Slots issued | Returned | Missed | Exhausted | Vetoed among returns | Accepted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B148 | 40 | 40 | 163,840 | 156,440 | 4,400 | 3,000 | 0 | 156,440 |
| B149 primary | 40 | 48 | 196,608 | 187,728 | 5,280 | 3,600 | 0 | 187,728 |
| B149 retained initial protocols | 16 | 16 | 65,536 | 62,576 | 1,760 | 1,200 | 0 | 62,576 |
| B150 primary, including T402 phase intervention | 40 | 48 | 196,608 | 187,728 | 5,280 | 3,600 | 10,778 | 176,950 |
| B150 retained initial T402 | 8 | 8 | 32,768 | 31,288 | 880 | 600 | 12,148 | 19,140 |

In B149, G462 pairs two profile readings per case. Its profile 1 reproduces the T398 counts on all eight settings. The two initial cohorts under T399 and G461 also reproduce these counts. Their executions and their alternative rules are documented. They cannot provide independent evidence for a repeated ordinary flavor measurement. T398 itself deliberately tests a reciprocity degeneracy. In B150 the 22,926 vetoes comprise 10,778 under T401 and 12,148 under the retained initial T402. The prospective T402 phase-compensation intervention issues two profiles per case and uses all 62,576 returned detections without a selection veto. A physical selection veto occurs after return and must stay distinct from loss or recorder exhaustion. On all eight original B150 fixtures, T402's conditional rate equals G464's joint rate divided by G463's tag rate. For case 4 these readouts use the same 1,727 joint positives, 2,503 selected returns and 3,911 total returns.

## Weighted statistical-mechanics histories

Within each batch, seven preparations are scored through five instruments or observables. Each preparation carries total probability one. All 35 physical ensemble readings are available, including 25 held-out rows. A dedicated terminal reader retains contributions from paths whose auxiliary contact log is full.

| Batch | Distinct preparations | Scored observable rows | Terminal states or path leaves, counted once across seven preparations | Largest exhausted weight in one preparation | Largest missed weight |
|---|---:|---:|---:|---:|---:|
| B151 | 7 | 35 | 112 | 0 | 0 |
| B152 | 7 | 35 | 2,384 | 0.709135844 | 0 |
| B153 | 7 | 35 | 13,408 | 0.503595628 | 0 |

G471 makes finite-recorder exhaustion its primary observable, using a status already available as an auxiliary reading in B153. G472 also requires a surviving interface and T408 measures zero flips. These scores are distinct functions of the same ensemble. The leaf counts give enumeration sizes. Multiplying them by the number of observables or treating leaves as equally likely would change the scientific meaning. Multiple numerical solvers and clean archive replays check the same prescribed model, calibration and cases. They do not add preparations, detections or laboratory observations.

Reproduce the accounting from the repository root with `python3 docs/count-denominators.py .`. The script checks the two detector accounting identities, normalization of every thermal preparation, the repeated B149 detector records, the original B150 count ratio and the shared B157 observables. [Audit script](count-denominators.py) · [Machine-readable totals](denominators.jsonl)
