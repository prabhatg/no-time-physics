# T435 · A local firing odometer survives fair rescheduling

The candidate passed 8/8 returned cohorts and the rival passed 2/8. At empty-bridge, the instrument read 5 and the rival predicted 1; signed error -4. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 0 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| isolated-cal | 1 | +0 | +0 |
| no-drive | 0 | +0 | +0 |
| left-priority | 3 | +0 | -2 |
| right-priority | 3 | +0 | -2 |
| left-loaded | 3 | +0 | -3 |
| right-loaded | 3 | +0 | -3 |
| empty-bridge | 5 | +0 | -4 |
| fully-repaired | 5 | +0 | -3 |

The central count equals the central component of the least nonnegative integer solution of the grounded balance problem. Terminal counts are invariant under any fair choice of enabled site. The tested variant of the rival was: Only the initial central occupancy determines its completed pairs. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 24 issued histories across 24 cohorts, 8 returned, 8 missed the telemetry route and 8 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Trigger a second count at a firing inside the avalanche before all contacts have stabilized.
