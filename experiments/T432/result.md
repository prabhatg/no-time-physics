# T432 · A disconnected contact has no clock-order dispersion

The candidate passed 8/8 returned cohorts and the rival passed 2/8. At reverse-coupling, the instrument read 0.21 and the rival predicted 0; signed error -0.21. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 1.943e-16 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| single-cal | 0 | +0 | +0 |
| uncoupled | 0 | +0 | +0 |
| one-pair | 0.015625 | +5.55112e-17 | -0.015625 |
| early-A | 0.1875 | +0 | -0.1875 |
| early-B | 0.1875 | +0 | -0.1875 |
| balanced | 0.1875 | -1.94289e-16 | -0.1875 |
| funded | 0.1875 | +0 | -0.1875 |
| reverse-coupling | 0.21 | +8.32667e-17 | -0.21 |

The excess records inversion area. Uniformly weighting the complete fair enumeration gives variance d² n m (n+m+1)/12 on a shared bond. The tested variant of the rival was: Only the partial order of the two input queues matters, giving a single clock value at each endpoint. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 207 issued histories across 24 cohorts, 69 returned, 69 missed the telemetry route and 69 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Check whether an independent mechanical instrument reads the physical ordering history.
