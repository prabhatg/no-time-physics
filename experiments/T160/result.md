# T160 · Matter-wave phase and pulse bookkeeping

The fitted short-source strength gave the two signs of the atom-interferometer response across two unused source placements. In either world the matching response law passed 8/8 scalar comparisons. Exchanging the probe-composition laws left only one of eight within tolerance.

| Geometry | World | Phase (rad) | Real fringe | Imaginary fringe | Bright-port probability |
|---|---|---|---|---|---|
| near | universal | 0.227383 | 0.974260 | 0.225429 | 0.987130 |
| near | selective | 0.306967 | 0.953254 | 0.302169 | 0.976627 |
| far | universal | -0.172645 | 0.985134 | -0.171788 | 0.992567 |
| far | selective | -0.233070 | 0.972962 | -0.230966 | 0.986481 |

## Frozen predictions

| Device world | Forecast law | Passed | Largest error / tolerance | Reading |
|---|---|---|---|---|
| universal | universal | 8 / 8 | 0.03475 | phase_rad |
| universal | selective | 1 / 8 | 7.91151 | phase_rad |
| selective | universal | 1 / 8 | 7.99316 | phase_rad |
| selective | selective | 8 / 8 | 0.04691 | phase_rad |

The universal near run had kinetic and potential action contributions −0.220347 and +0.227383 radians. After their sum, the laser added +0.226958 and the separated exit packets contributed −0.006611 radians. The zero-source closure residual was 8.11×10⁻¹¹ rad. The near source-on upper and lower packets finished roughly 5.25×10⁻¹¹ m apart. The independent first-order unperturbed-path integral reproduces the detected signal at the registered precision. The underlying atom action, photon recoil ħk, pulse schedule and spatial potential were assumed. A supplementary complex-modulus check of the two matched matter-wave quadratures gave maximum error 0.000469.

The common B51 κ estimate produces μ = (4.1064194 ± 0.0225531)×10⁻⁸ m³/s² under the assumed four fractional energy replicas. This uncertainty carries the short source-meter fit only. The chosen 2×10⁻²³ energy fraction, geometry, composition law, SI standards and instrument calibrations are additional inputs. All targets are synthetic. The model comparisons share the same source and geometry, so pass counts are descriptive. [Source readings](source-meter.json) · [Assumptions and thresholds](protocol.md).

[Raw observables](raw.csv) · [All numerical forecasts and calibration uncertainties](predictions.csv) · [Scored residuals](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration/code commit was `87906bd8a55363d1710c931583851a8e956c9898` and the forecast commit was `10351876943b43577f02a6bdf556d06ec0b56d7f`.
