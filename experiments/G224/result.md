# G224 · Finite calorimetry limits transfer precision

The matched finite-bath model passed 15/16 comparisons in the universal world and 13/16 in the selective world. All four failed fixed-tolerance forecasts are preserved. A canonical fixed-temperature reservoir passed three universal-world rows and one selective-world row.

| Geometry | World | Final excited probability | Net drive work | Bath gain | Matter gain | Bath-change variance |
|---|---|---|---|---|---|---|
| near | universal | 0.390812 | 3.705472 | 3.667654 | 0.037818 | 5.920551 |
| near | selective | 0.400006 | 5.091301 | 5.047507 | 0.043794 | 11.175317 |
| far | universal | 0.350769 | 0.846206 | 0.834416 | 0.011790 | 2.490357 |
| far | selective | 0.355524 | 1.179532 | 1.164652 | 0.014880 | 4.053784 |

Work and energy columns use kBTref. The variance uses (kBTref)².

## Frozen predictions

| Device world | Forecast law | Passed | Largest error / tolerance | Reading |
|---|---|---|---|---|
| universal | universal | 15 / 16 | 1.90391 | fluctuation |
| universal | selective | 4 / 16 | 521.85599 | fluctuation |
| universal | canonical | 3 / 16 | 38.25949 | fluctuation |
| selective | universal | 4 / 16 | 527.38057 | fluctuation |
| selective | selective | 13 / 16 | 3.62067 | fluctuation |
| selective | canonical | 1 / 16 | 510.35527 | fluctuation |

The universal near variance missed by 0.019039 (kBTref)² against a 0.01 threshold. The propagated one-standard-uncertainty source contribution to the same prediction was 0.068267. In the selective world the near recovered-work component missed by 0.012004 and near/far variances missed by 0.036207 and 0.010535. The fitted source differs from the device setting by about 0.279 of the source calibration standard uncertainty; the absolute tolerance is more demanding than its propagated precision for several observables. The branch ledger accounts for the work delivered to the pinned two-site Hamiltonian and the corresponding matter/bath energy change. The external cost of transporting the source is outside this cycle.

The common B51 κ estimate produces μ = (4.1064194 ± 0.0225531)×10⁻⁸ m³/s² under the assumed four fractional energy replicas. This uncertainty carries the short source-meter fit only. The chosen 2×10⁻²³ energy fraction, geometry, composition law, SI standards and instrument calibrations are additional inputs. All targets are synthetic. The model comparisons share the same source and geometry, so pass counts are descriptive. [Source readings](source-meter.json) · [Assumptions and thresholds](protocol.md).

[Raw observables](raw.csv) · [All numerical forecasts and calibration uncertainties](predictions.csv) · [Scored residuals](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration/code commit was `7aec2f2716456a0376f73ee11d76a89c9db531f7` and the forecast commit was `5f6c6e310978c492932a007bb17df9c2f440f6cd`.
