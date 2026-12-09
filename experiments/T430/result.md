# T430 · A shared local bond obstructs a single scalar clock

The candidate passed 8/8 returned cohorts and the rival passed 3/8. At reverse-coupling, the instrument read -1.8 and the rival predicted 0; signed error +1.8. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 8.882e-16 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| single-cal | 0 | +0 | +0 |
| uncoupled | 0 | +0 | +0 |
| one-pair | 0.25 | +4.44089e-16 | -0.25 |
| early-A | 1.5 | -8.88178e-16 | -1.5 |
| early-B | 0 | +0 | +0 |
| balanced | 0.75 | -1.11022e-16 | -0.75 |
| funded | 1.5 | -8.88178e-16 | -1.5 |
| reverse-coupling | -1.8 | +6.66134e-16 | +1.8 |

The spin surplus is the directional cross-coupling times the number of A contacts preceding B. The tested variant of the rival was: Both clocks depend only on the endpoint occupations. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 51 issued histories across 24 cohorts, 17 returned, 17 missed the telemetry route and 17 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Test whether a physically powered local correction cancels the elementary diamond defect.
