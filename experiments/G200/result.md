# G200 · Effective flavour conversion with two losses

On the six-bond reactive ring the far conversion fraction was 0.15694 with the slabs and 0.29876 in the control. Converted mass per original launch was 0.01932 and 0.04740 respectively. The two loss channels together absorbed 0.17484 of launches with the slabs and 0.13503 in the control. The remaining circulating mass at the deadline was 0.00515 and 0.00373. Changes in accepted flavour and changes in total yield can therefore be checked separately.

## Frozen predictions and failures

The three isolated-junction detectors recorded 63,189, 257,848 and 28,946 counts at port 1 from 350,000 launches each, in the single, plus and minus preparations. Their common action estimate was 1.3818753 ± 0.0028878 radians (one standard error). The five B44 instruments reused these exact counts. Numerical forecasts from `6481810` cover all three held rings, both preparations and both candidate electric responses.

| Generated fixture | Frozen prediction | Within 0.01 | Largest error |
|---|---|---:|---:|
| ordinary | ordinary | 48/48 | 0.000752 |
| ordinary | reactive | 36/48 | 0.041098 |
| reactive | ordinary | 36/48 | 0.039764 |
| reactive | reactive | 48/48 | 0.000724 |

The largest lower bound on worst-world error from the same short calibration is **0.020189**. It equals half the exact separation for `home_survival_yield` on the 4-bond vacuum preparation. The absolute-error metric uses the registered observable’s native units. 24 individual forecasts failed. Their inputs and values remain in [the frozen predictions](predictions.csv) and [the complete score ledger](scores.csv). The largest one-standard-error numerical sensitivity among the candidate readings is 0.001160. This delta-method calculation varies the calibration angle alone. Held observations are exact simulated ensemble probabilities.

## Physical interpretation and checks

The largest same-calibration ambiguity is in the four-bond vacuum control’s home survival yield, 0.73719 versus 0.69681. Coherent rotation, slab forward scattering and the two dissipative channels are assumed instrument laws. This is a neutral flavour subsystem riding a charged carrier with engineered couplings. The tests identify acceptance effects within effective mixing models. They do not measure neutrino properties or derive a microscopic weak interaction.

The independent full-link and reduced-winding propagators differed by at most 2.22e-16 at the generating angle. Both use the registered local instrument operators. All 12 balances closed within 2×10⁻¹² after adding both exit pads, timeout and any mode losses. Deadline mass still in the ring ranged from 0.001264 to 0.005917 per original launch. The carrier had to reach a port to register. The pads are ideal absorbers in a synchronized discrete-layer model. This apparatus supplies the external phase scale, graph and unit layer. Its outputs establish operational comparisons within those assumptions.

[Full observations](observations.csv) · [Unselected arrivals, losses and timeouts](arrivals.csv) · [Identifiability bounds](ambiguity.csv) · [Independent validation](checks.csv) · [Registered physical assumptions](protocol.md) · [Figure](figure.svg)
