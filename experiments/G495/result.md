# G495 · Separating two material responses to a finite transport budget

The candidate passed 8/8 returned cohorts and the rival passed 2/8. At unlimited, the instrument read 0.09125 and the rival predicted 0.03125; signed error -0.06. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 1.457e-16 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| bare-cal | 0.0416666667 | +1.45717e-16 | +1.45717e-16 |
| unlimited | 0.09125 | -5.55112e-17 | -0.06 |
| scarce | 0.0688839286 | +1.11022e-16 | -0.03 |
| active-recharge | 0.0794642857 | +8.32667e-17 | -0.04 |
| heat-only | 0.0621428571 | +1.31839e-16 | -0.02 |
| A-first | 0.11 | +1.249e-16 | -0.06 |
| B-first | 0.03125 | +0 | +0 |
| asymmetric | 0.100952381 | +8.32667e-17 | -0.06 |

Calibrate the bare guide and single insert separately; the differential deformation contains both mechanical contributions. The tested variant of the rival was: Only the stiffened guide changes the differential deformation. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 294 issued histories across 24 cohorts, 98 returned, 98 missed the telemetry route and 98 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Release actual stored packets into a separate lift under a constant load.
