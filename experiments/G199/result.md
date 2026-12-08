# G199 · Colour transport past a local quantum impurity

On the six-bond reactive ring, the far capture per launch was 0.22300 with the impurity exchanging colour and 0.22684 with exchange decoupled. Flipped impurity mass reaching that pad rose from zero in the control to 0.02822. Observing this transfer requires an actual mobile–impurity encounter at the far junction. The largest ambiguity is in the four-bond decoupled control, where the home singlet mass ranges from 0.71493 to 0.77461 across the two fixtures.

## Frozen predictions and failures

The three isolated-junction detectors recorded 63,189, 257,848 and 28,946 counts at port 1 from 350,000 launches each, in the single, plus and minus preparations. Their common action estimate was 1.3818753 ± 0.0028878 radians (one standard error). The five B44 instruments reused these exact counts. Numerical forecasts from `b8914e7` cover all three held rings, both preparations and both candidate electric responses.

| Generated fixture | Frozen prediction | Within 0.01 | Largest error |
|---|---|---:|---:|
| ordinary | ordinary | 30/30 | 0.000722 |
| ordinary | reactive | 14/30 | 0.060472 |
| reactive | ordinary | 15/30 | 0.059058 |
| reactive | reactive | 30/30 | 0.000792 |

The largest lower bound on worst-world error from the same short calibration is **0.029840**. It equals half the exact separation for `home_returned_singlet_mass` on the 4-bond decoupled preparation. The absolute-error metric uses the registered observable’s native units. 31 individual forecasts failed. Their inputs and values remain in [the frozen predictions](predictions.csv) and [the complete score ledger](scores.csv). The largest one-standard-error numerical sensitivity among the candidate readings is 0.001221. This delta-method calculation varies the calibration angle alone. Held observations are exact simulated ensemble probabilities.

## Physical interpretation and checks

A position-dependent change of colour frame changed any scored reading by at most 8.89×10⁻¹⁶. This tests the common local basis transformation for matter and prescribed links, including a transformed impurity analyzer. Singlet return and impurity flips constrain a limited charged transport model with a dynamical matter defect. The non-Abelian connection, colour dimension and its coupling are supplied. The model has no dynamical SU(3) field, confinement or nuclear bound states.

The independent full-link and reduced-winding propagators differed by at most 1.11e-16 at the generating angle. Both use the registered local instrument operators. All 12 balances closed within 2×10⁻¹² after adding both exit pads, timeout and any mode losses. Deadline mass still in the ring ranged from 0.014621 to 0.041210 per original launch. The carrier had to reach a port to register. The pads are ideal absorbers in a synchronized discrete-layer model. This apparatus supplies the external phase scale, graph and unit layer. Its outputs establish operational comparisons within those assumptions.

[Full observations](observations.csv) · [Unselected arrivals, losses and timeouts](arrivals.csv) · [Identifiability bounds](ambiguity.csv) · [Independent validation](checks.csv) · [Registered physical assumptions](protocol.md) · [Figure](figure.svg)
