# T436 · A local trigger can resolve order despite equal eventual counts

The candidate passed 8/8 returned cohorts and the rival passed 7/8. At right-priority, the instrument read 0 and the rival predicted 2; signed error +2. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 0 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| isolated-cal | 0 | +0 | +0 |
| no-drive | 0 | +0 | +0 |
| left-priority | 2 | +0 | +0 |
| right-priority | 0 | +0 | +2 |
| left-loaded | 4 | +0 | +0 |
| right-loaded | 0 | +0 | +0 |
| empty-bridge | 3 | +0 | +0 |
| fully-repaired | 2 | +0 | +0 |

The trigger-conditioned count requires the causal order of the two physical firing records. The tested variant of the rival was: Replace actual priority by the left-first service word that agrees when there is a single enabled path. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 24 issued histories across 24 cohorts, 8 returned, 8 missed the telemetry route and 8 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Replace the perfectly transmitting central bond with a finite saturable link to see if event order persists in the terminal clocks.
