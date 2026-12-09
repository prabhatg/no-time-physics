# G497 · A hidden routing imbalance alters the internal bridge mark

The candidate passed 8/8 returned cohorts and the rival passed 1/8. At A-first, the instrument read 0.03 and the rival predicted 0.02870813397; signed error -0.001291866029. Counts are cohorts of the registered fair histories, with counts of individual paths below. The largest absolute candidate error was 6.939e-18 at a frozen tolerance of 10⁻⁸.

| Cohort | Observed | Candidate − observed | Rival − observed |
|---|---:|---:|---:|
| bare-cal | 0.0394736842 | -6.93889e-18 | -0.000257998 |
| unlimited | 0.0194805195 | +0 | +0 |
| scarce | 0.0289615385 | +0 | -0.000253404 |
| active-recharge | 0.0273837927 | +0 | -0.000209081 |
| heat-only | 0.0336363636 | +0 | -0.00030303 |
| A-first | 0.03 | +0 | -0.00129187 |
| B-first | 0.03 | +0 | -0.00129187 |
| asymmetric | -0.016662014 | +0 | +0.00030679 |

A local two-node stiffness matrix transfers the signed load using both individual tooth counts. The tested variant of the rival was: Redistribute completed services equally between the left and right routes before predicting their stiffness. The readings apply to the calibrated synthetic apparatus and supplied records listed in its [protocol](protocol.md).

Of 294 issued histories across 24 cohorts, 98 returned, 98 missed the telemetry route and 98 exhausted the receiver. Failures internal to a functioning receiver remain in its returned cohort and affect its registered observable. [History counts](issued.csv) · [Underlying local traces](event-traces.json)

![Returned cohorts and both predictions](figure.svg)

**Follow-up.** Test local firing dynamics whose eventual counts are invariant under fair service, then search for a returning clock or material mark that breaks that invariance.
