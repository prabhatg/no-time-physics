# T135 · Two travelling clock materials

On the six-bond reactive ring, the far doublet read 0.05667 + 0.41533i and the exchange dimer read −0.61329 + 0.35724i in the ratio preparation. Changing the dimer susceptibility on one bond moved its reading to −0.68331 + 0.14828i. The doublet also moved, to 0.05897 + 0.42343i, because the changed clock interaction can change which histories reach the detector. These are phases and visibilities inferred from local quadratures. The clock continues operating during every hop until an actual exit.

## Frozen predictions and failures

The three isolated-junction detectors recorded 63,189, 257,848 and 28,946 counts at port 1 from 350,000 launches each, in the single, plus and minus preparations. Their common action estimate was 1.3818753 ± 0.0028878 radians (one standard error). The five B44 instruments reused these exact counts. Numerical forecasts from `574f492` cover all three held rings, both preparations and both candidate electric responses.

| Generated fixture | Frozen prediction | Within 0.01 | Largest error |
|---|---|---:|---:|
| ordinary | ordinary | 36/36 | 0.004488 |
| ordinary | reactive | 2/36 | 0.123326 |
| reactive | ordinary | 1/36 | 0.129502 |
| reactive | reactive | 36/36 | 0.005498 |

The largest lower bound on worst-world error from the same short calibration is **0.063510**. It equals half the exact separation for `far_B` on the 8-bond ratio preparation. The absolute-error metric uses the registered observable’s native units. 69 individual forecasts failed. Their inputs and values remain in [the frozen predictions](predictions.csv) and [the complete score ledger](scores.csv). The largest one-standard-error numerical sensitivity among the candidate readings is 0.008462. This delta-method calculation varies the calibration angle alone. Held observations are exact simulated ensemble probabilities.

## Physical interpretation and checks

All 24 pooled clock-pair tests met the necessary common-interval moment bound. Disk excess ran from −0.48319 to −0.09002. The largest ambiguity appears on the eight-bond ratio ring in the far dimer. The isolated data therefore support several distinguishable reunion forecasts at the required precision. This test gives no exclusion of a shared random interval in the pooled data. The clock rotation rates, exchange action, phase reference and coherent transport were supplied.

The independent full-link and reduced-winding propagators differed by at most 3.51e-16 at the generating angle. Both use the registered local instrument operators. All 12 balances closed within 2×10⁻¹² after adding both exit pads, timeout and any mode losses. Deadline mass still in the ring ranged from 0.007954 to 0.038816 per original launch. The carrier had to reach a port to register. The pads are ideal absorbers in a synchronized discrete-layer model. This apparatus supplies the external phase scale, graph and unit layer. Its outputs establish operational comparisons within those assumptions.

[Full observations](observations.csv) · [Unselected arrivals, losses and timeouts](arrivals.csv) · [Identifiability bounds](ambiguity.csv) · [Independent validation](checks.csv) · [Registered physical assumptions](protocol.md) · [Figure](figure.svg)
