# G223 · Tidal stretch and the timing of a light return

The near source stretched the universal spring ruler by 3.562403 nm and reduced its differential-mode period by 53.279687 ns. Its left-end clock recorded a 23.765796 attosecond increase in return time. All eight comparisons passed for each matching response law. The crossed rules passed four of eight.

| Geometry | World | Extension (nm) | Period change (ns) | Round-trip change (as) | Propagation residual (10⁻³³ s) |
|---|---|---|---|---|---|
| near | universal | 3.562403 | -53.279687 | 23.765796 | 0.264491 |
| near | selective | 2.938983 | -43.955741 | 19.606782 | 0.264491 |
| far | universal | 0.110515 | -12.616906 | 0.737276 | -0.127434 |
| far | selective | 0.091175 | -10.408948 | 0.608253 | -0.127434 |

## Frozen predictions

| Device world | Forecast law | Passed | Largest error / tolerance | Reading |
|---|---|---|---|---|
| universal | universal | 8 / 8 | 0.27139 | period_ns |
| universal | selective | 4 / 8 | 31.30371 | period_ns |
| selective | universal | 4 / 8 | 30.80843 | period_ns |
| selective | selective | 8 / 8 | 0.22389 | period_ns |

The round trip is dominated by the independently read mechanical displacement. The near universal propagation residual was +0.264491×10⁻³³ s, evaluated directly from the left-local lapse. The far residual had the opposite sign. These tiny model corrections assume the one-dimensional supported weak-field metric and have no demonstrated experimental timing resolution. The rod displacement is a material response and the return is an optical measurement. Their agreement is conditional on the supplied mechanical, optical and geometric inputs.

The common B51 κ estimate produces μ = (4.1064194 ± 0.0225531)×10⁻⁸ m³/s² under the assumed four fractional energy replicas. This uncertainty carries the short source-meter fit only. The chosen 2×10⁻²³ energy fraction, geometry, composition law, SI standards and instrument calibrations are additional inputs. All targets are synthetic. The model comparisons share the same source and geometry, so pass counts are descriptive. [Source readings](source-meter.json) · [Assumptions and thresholds](protocol.md).

[Raw observables](raw.csv) · [All numerical forecasts and calibration uncertainties](predictions.csv) · [Scored residuals](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration/code commit was `2366379851f1107ae5fd2a54f769d059d6565b81` and the forecast commit was `3af406b77603bd61f646afe6084600c64fcbe5c5`.
