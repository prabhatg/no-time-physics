# T09 · A common contact profile fixes the ratio of probe readings

In the two-arm reunion simulator, the two probes saw the same spatial contact profile at different strengths. On three held-out routes their signed readings obeyed **Q_B = 1.5 Q_A**. Changing B's coupling at just one site on the repeated-contact route raised its reading from the ratio prediction of +0.023190 to +0.077483. The ratio in the original apparatus follows from how the carrier shares its excitation. It requires no assignment of an elapsed interval to a route.

## Two predictions from the separate calibrations

Each stationary probe was prepared alone with the source. A calibration of duration 1/4 in units of ℏ/J returned signed readings +0.327195 for A and +0.479426 for B. On the ascending branch these fix g_A/J = 2/3 and g_B/J = 1. Both independently measured responses at durations 1/2 and 3/4 agreed with sin(2g_j d) within 2×10⁻¹⁶. On a route we interpreted A on the common ascending branch of those curves. If each isolated calibration transfers intact to the joint apparatus, it predicts Q_B = sin(1.5 asin Q_A). The alternative contact model predicts Q_B = 1.5 Q_A.

| Proportional route | Delivered mass | Q_A | Measured Q_B | Bright-state Q_B | Isolated-calibration Q_B |
|---|---:|---:|---:|---:|---:|
| Blank | 0.500000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| Staggered | 1.000000 | +0.123477 | +0.185215 | +0.185215 | +0.184623 |
| Repeated | 1.000000 | +0.040803 | +0.061204 | +0.061204 | +0.061183 |
| Sparse | 1.000000 | +0.136971 | +0.205457 | +0.205457 | +0.204649 |

All three routes put A on the calibrated branch. The largest A response, 0.136971, missed the frozen 0.15 threshold. The largest discrepancy from the isolated phase prediction, +0.000808, also missed the frozen 0.001 threshold. The two functions have the same slope at zero and first differ by (5/16) Q_A³ to leading order. That makes signed phase alone a weak discriminator at these readings. As a supplementary comparison, the sparse route gave p_A = 0.138348 and p_B = 0.311284. Applying the inferred d_A = 0.103052 to the separate pure-probe population laws gives 0.004712 and 0.010582. The inference from Q_A does poorly on the populations even here. [Calibration](calibration.csv) · [All route readings](readings.csv) · [Figure](T09_profiles.svg)

## Why the proportional response is exact in this model

Let G = √(g_A²+g_B²) and write the bright internal state as C = (g_A A+g_B B)/G. At site k the exchange operator is G f_k (|S⟩⟨C|+|C⟩⟨S|). Its orthogonal combination D = (g_B A−g_A B)/G has no source. Spatial hopping is identical for all internal states, the port removes each at the same rate, and the launch has no D amplitude. Consequently D stays empty at every site. This gives the amplitude identity b=(g_B/g_A)a on every port arrival, even after reflection. Taking products with the conjugate source amplitude, accumulating the port density over arrivals and dividing by its trace preserve the factor. Both source-relative quadratures scale by 1.5 and p_B scales by 2.25 relative to p_A. The [formal supplement](formal/README.md) checks the local algebra, finite sums and the criterion for a second reading to be determined by the first. The largest residual across these three identities and four proportional cases was 6.5×10⁻¹⁵. Each reading refers to ensemble averages on repeated preparations with the appropriate analyzer setting.

Adding +0.25 to B's profile at the last active site on the lower arm changes Q_B−1.5 Q_A by −0.005073 (staggered), +0.054293 (repeated) and +0.026178 (sparse), relative to zero in the proportional cases. Two of the three exceed the frozen 0.01 threshold, which required one. The sign and magnitude depend on the route. The full table includes shifts of −0.25 and +1. The blank retained half its launch mass in a dark spatial subspace and produced zero probe response in the collected half.

## Benchmarks, failures and physical scope

The balance method integrates out the evaluator time. A separately assembled full-position generator propagated the same launch and accumulated all nine unnormalized port-density entries. At the frozen cutoff of 65,536, the staggered cases with shifts −0.25 and +0.25 missed the 10⁻⁷ benchmark tolerance, with maximum errors of 3.10×10⁻⁷ and 2.97×10⁻⁶. Surviving material at that gate accounted for the discrepancy. A **post-score** extension to 4,194,304 reduced the corresponding errors to 4.94×10⁻¹³ and 1.56×10⁻¹⁴. Across all 13 cases the extended maximum was 1.10×10⁻¹¹. The original score remains **70 of 74 checks**, including the two missed signal-size requirements. The first implementation attempt stopped before scoring because of a calibration container type error. The fix changed no protocol or input. [Raw port states](density.csv) · [Frozen checks](checks.csv) · [Cutoff diagnostic](refinement.csv)

The simulator supplies a graph, uniform hopping, ℏ/J, a resonant internal Hamiltonian, real aligned couplings, a prepared carrier, an external bench clock for calibration and a probe-insensitive ideal absorbing port. A common material response is sufficient to produce agreement across routes in this model. Establishing a transferable duration would require explaining how independent probes acquire physical rates that continue to work across changes of material and route. T09 tests a specific coupling condition and cannot decide whether time emerges in nature. [Frozen protocol](T09_protocol.md) · [Replay instructions](README.md)
