# G498 · Directional boundary discharge loads an independent ruler

The candidate passed 8/8 returned cohorts and the rival passed 5/8. At right-loaded, the instrument read 3.734722222 and the rival predicted 3.7675; signed error +0.03277777778. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 8.882e-16 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| isolated-cal | 3.0625 | +0 | +0 |
| no-drive | 3.0625 | +0 | +0 |
| left-priority | 3.5325 | +4.44089e-16 | +4.44089e-16 |
| right-priority | 3.5325 | +4.44089e-16 | +4.44089e-16 |
| left-loaded | 3.80027778 | +0 | -0.0327778 |
| right-loaded | 3.73472222 | +4.44089e-16 | +0.0327778 |
| empty-bridge | 4.0025 | +8.88178e-16 | +8.88178e-16 |
| fully-repaired | 3.57138889 | +0 | +0.0136111 |

Directional sink fluxes, the calibrated two insert compliances and a known dead load predict the stabilized terminal mark. The tested variant of the rival was: Half the total outward flux is assigned to each direction. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 24 issued histories across 24 cohorts, 8 returned, 8 missed the telemetry route and 8 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Restore the damaged interior transmission link locally and use a second avalanche to test how many inserts can actually be loaded.
