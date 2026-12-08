# G198 · Transferred charge, electric record and independent range

On the six-bond reactive ring, a spread initial flux delivered 0.23385 units of charge per launch to the far pad, against 0.15661 from sharp zero flux. The associated electric-energy numerators were 1.63680 and 0.32582 in assigned gap units per launch. The home energy numerator on the spread preparation gives the largest same-calibration separation. It equals 4.65853 in the ordinary fixture and 4.31322 in the reactive fixture.

## Frozen predictions and failures

The three isolated-junction detectors recorded 63,189, 257,848 and 28,946 counts at port 1 from 350,000 launches each, in the single, plus and minus preparations. Their common action estimate was 1.3818753 ± 0.0028878 radians (one standard error). The five B44 instruments reused these exact counts. Numerical forecasts from `b6fcda3` cover all three held rings, both preparations and both candidate electric responses.

| Generated fixture | Frozen prediction | Within 0.01 | Largest error |
|---|---|---:|---:|
| ordinary | ordinary | 30/30 | 0.005240 |
| ordinary | reactive | 11/30 | 0.349382 |
| reactive | ordinary | 11/30 | 0.341865 |
| reactive | reactive | 30/30 | 0.005476 |

The largest lower bound on worst-world error from the same short calibration is **0.172656**. It equals half the exact separation for `home_electric_energy_mass` on the 6-bond spread preparation. The absolute-error metric uses the registered observable’s native units. 38 individual forecasts failed. Their inputs and values remain in [the frozen predictions](predictions.csv) and [the complete score ledger](scores.csv). The largest one-standard-error numerical sensitivity among the candidate readings is 0.008436. This delta-method calculation varies the calibration angle alone. Held observations are exact simulated ensemble probabilities.

## Physical interpretation and checks

Rod placement on a separately relabelled graph gave 2, 3 and 4 bonds. The earliest far capture above 10⁻¹² agreed for all 12 cases. The Z3 query returned unsat for a failed end-point Gauss relation under a single exchange. Agreement tests interval counts on supplied adjacency with one-hop propagation. Conversion to metres, electric stiffness and energy/work balance require additional apparatus. The toy link has five electric levels and no transverse field.

The independent full-link and reduced-winding propagators differed by at most 8.88e-16 at the generating angle. Both use the registered local instrument operators. All 12 balances closed within 2×10⁻¹² after adding both exit pads, timeout and any mode losses. Deadline mass still in the ring ranged from 0.004142 to 0.063223 per original launch. The carrier had to reach a port to register. The pads are ideal absorbers in a synchronized discrete-layer model. This apparatus supplies the external phase scale, graph and unit layer. Its outputs establish operational comparisons within those assumptions.

[Full observations](observations.csv) · [Unselected arrivals, losses and timeouts](arrivals.csv) · [Identifiability bounds](ambiguity.csv) · [Independent validation](checks.csv) · [Registered physical assumptions](protocol.md) · [Figure](figure.svg)
