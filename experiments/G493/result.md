# G493 · A marked elastic ruler with irreversible inter-port latches

The candidate passed 8/8 returned cohorts and the rival passed 3/8. At reverse-coupling, the instrument read 2.8825 and the rival predicted 2.05; signed error -0.8325. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 1.776e-15 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| single-cal | 2.05 | +0 | +0 |
| uncoupled | 2.05 | +0 | +0 |
| one-pair | 2.1425 | +0 | -0.0925 |
| early-A | 2.605 | +8.88178e-16 | -0.555 |
| early-B | 2.05 | +0 | +0 |
| balanced | 2.19625 | +0 | -0.22125 |
| funded | 2.73 | +4.44089e-16 | -0.63 |
| reverse-coupling | 2.8825 | +1.77636e-15 | -0.8325 |

A series chain grows by one calibrated unloaded span and one incremental compliance per latched insert. The tested variant of the rival was: Only the number of endpoint packets and guide stiffness are needed. The rival treats inserts as mechanically inactive. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 51 issued histories across 24 cohorts, 17 returned, 17 missed the telemetry route and 17 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Apply release pins with sufficient and insufficient energy and read which bonds are actually recovered.
