# T136 · A physical route mark and a conditioned clock

On the six-bond reactive ring, marking the seam changed far capture per launch from 0.23036 to 0.13698. The plus eraser channel retained mass 0.11518 and clock 0.07100 + 0.42502i in both preparations. In the marked minus channel the mass fell to 0.02180 and the clock read 0.00588 − 0.19351i. The two absolute masses add back to the far yield. Conditioning alone would conceal how many carriers failed to reach this readout.

## Frozen predictions and failures

The three isolated-junction detectors recorded 63,189, 257,848 and 28,946 counts at port 1 from 350,000 launches each, in the single, plus and minus preparations. Their common action estimate was 1.3818753 ± 0.0028878 radians (one standard error). The five B44 instruments reused these exact counts. Numerical forecasts from `b272f39` cover all three held rings, both preparations and both candidate electric responses.

| Generated fixture | Frozen prediction | Within 0.01 | Largest error |
|---|---|---:|---:|
| ordinary | ordinary | 60/60 | 0.001360 |
| ordinary | reactive | 8/60 | 0.566211 |
| reactive | ordinary | 8/60 | 0.565628 |
| reactive | reactive | 60/60 | 0.005946 |

The largest lower bound on worst-world error from the same short calibration is **0.282814**. It equals half the exact separation for `far_minus_clock` on the 4-bond marked preparation. The absolute-error metric uses the registered observable’s native units. 104 individual forecasts failed. Their inputs and values remain in [the frozen predictions](predictions.csv) and [the complete score ledger](scores.csv). The largest one-standard-error numerical sensitivity among the candidate readings is 0.009158. This delta-method calculation varies the calibration angle alone. Held observations are exact simulated ensemble probabilities.

## Physical interpretation and checks

The largest same-calibration separation occurs at the four-bond marked far minus clock. It is approximately zero in the ordinary fixture and −0.55654 − 0.10099i in the reactive fixture. An exit-selected timing witness depends on the route mark, electric feedback and analyzer. Reversible marking, an ideal X basis, Born probabilities, and external reset availability are supplied measurement assumptions.

The independent full-link and reduced-winding propagators differed by at most 5.39e-16 at the generating angle. Both use the registered local instrument operators. All 12 balances closed within 2×10⁻¹² after adding both exit pads, timeout and any mode losses. Deadline mass still in the ring ranged from 0.005556 to 0.087423 per original launch. The carrier had to reach a port to register. The pads are ideal absorbers in a synchronized discrete-layer model. This apparatus supplies the external phase scale, graph and unit layer. Its outputs establish operational comparisons within those assumptions.

[Full observations](observations.csv) · [Unselected arrivals, losses and timeouts](arrivals.csv) · [Identifiability bounds](ambiguity.csv) · [Independent validation](checks.csv) · [Registered physical assumptions](protocol.md) · [Figure](figure.svg)
