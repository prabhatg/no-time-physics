# T161 · Two clock readouts driven by a finite source gate

The same fitted source strength predicted the signed displacements of a mechanical clock and the differential proper phase of an optical transition on both source layouts. Each matching rule passed 10/10 scalar comparisons. Both crossed rules passed the four raw fringe quadratures, all nearly identical at 0.01 resolution.

| Geometry | World | Mechanical x / scale | Mechanical −v / ω scale | Differential optical phase (nrad) |
|---|---|---|---|---|
| near | universal | 0.630360 | -0.068853 | -0.795884 |
| near | selective | 0.520047 | -0.056804 | -1.074443 |
| far | universal | -0.261540 | 0.094521 | 0.329951 |
| far | selective | -0.215771 | 0.077980 | 0.445434 |

## Frozen predictions

| Device world | Forecast law | Passed | Largest error / tolerance | Reading |
|---|---|---|---|---|
| universal | universal | 10 / 10 | 0.12161 | optical_nrad |
| universal | selective | 4 / 10 | 27.69176 | optical_nrad |
| selective | universal | 4 / 10 | 27.97755 | optical_nrad |
| selective | selective | 10 / 10 | 0.16418 | optical_nrad |

The near universal clock accumulated −0.795884 nrad relative to the stationary reference. Multiplying the optical potential coupling by 1.35 gave −1.074443 nrad. Their raw imaginary fringes differ by only 2.79×10⁻¹⁰. The comparisons at 0.01 nrad use an ideal signed phase diagnostic. A physical instrument resolving that diagnostic was not demonstrated. The spring and optical frequency were separately calibrated in the declared units. The independent mechanical motion and optical proper phase both use an imposed continuous time coordinate. A supplementary complex-modulus check of the two matched mechanical quadratures gave maximum error 0.000969.

The common B51 κ estimate produces μ = (4.1064194 ± 0.0225531)×10⁻⁸ m³/s² under the assumed four fractional energy replicas. This uncertainty carries the short source-meter fit only. The chosen 2×10⁻²³ energy fraction, geometry, composition law, SI standards and instrument calibrations are additional inputs. All targets are synthetic. The model comparisons share the same source and geometry, so pass counts are descriptive. [Source readings](source-meter.json) · [Assumptions and thresholds](protocol.md).

[Raw observables](raw.csv) · [All numerical forecasts and calibration uncertainties](predictions.csv) · [Scored residuals](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration/code commit was `01510d7e34a1fde28312fce3accc2702ef7a7680` and the forecast commit was `3a9fa477d0b72e927d14aebaa7e8370655c33e46`.
