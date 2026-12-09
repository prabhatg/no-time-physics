# T434 · A return triggers a second motor reading after physical recharge

The candidate passed 8/8 returned cohorts and the rival passed 6/8. At active-recharge, the instrument read 1.5 and the rival predicted 0; signed error -1.5. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 0 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| bare-cal | 0 | +0 | +0 |
| unlimited | 1.5 | +0 | +0 |
| scarce | 0.3 | +0 | +0 |
| active-recharge | 1.5 | +0 | -1.5 |
| heat-only | 0 | +0 | +0 |
| A-first | 0 | +0 | +0 |
| B-first | 0 | +0 | +0 |
| asymmetric | 0.8 | +0 | -0.4 |

The sampled count follows the actual local reserve and recharge transitions. The tested variant of the rival was: Treat every spent packet as lost to future motion; the exhausted initial reserve stops A. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 294 issued histories across 24 cohorts, 98 returned, 98 missed the telemetry route and 98 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Read two-source mechanical elasticity after the same finite reserve interventions.
