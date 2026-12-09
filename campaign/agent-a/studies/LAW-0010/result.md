# LAW-0010 · A quasar clock did not separate redshift stretch from intrinsic calibration on the held sample

The supernova stretch calibration forecast the fitted variability times of 90 held quasars with RMS error **0.37419 dex**, compared with **0.38392 dex** for a static propagation rule. The paired squared-loss improvement was **0.007372 dex²**, with a registered 99% bootstrap interval of **−0.004699 to +0.020871 dex²**. Both rules survive this transfer criterion. The data also leave mild stretching and source evolution viable.

| Propagation exponent | Held RMS error (dex) | Held MSE minus DES (dex²) | Paired 99% bootstrap interval (dex²) | High-minus-low signed residual (dex) |
|---|---:|---:|---:|---:|
| Supernova transfer, 1.003 | .374193 | 0 | Reference | +.012011 |
| FLRW, 1 | .374207 | +.000010 | −.000212 to +.000285 | +.012215 |
| Mild stretch, .85 | .375022 | +.000621 | −.001279 to +.002750 | +.022433 |
| No propagation stretch, 0 | .383917 | +.007372 | −.004699 to +.020871 | +.080335 |

A separate regression using weighted normal equations reconstructed all central predictions to 1.83×10⁻¹⁴ dex. All 270 held band medians were present across the 90 objects, with 44 above the training-median redshift and 46 below. Median lower and upper fitted-timescale errors across those bands were 0.3200 and 0.5581 dex. Three bands from one quasar share a source and observing history. Their measurements entered each bootstrap together. A further 100 objects with 300 bands supplied the separate source calibration.

The original 190-object analysis found a main-model posterior exponent of 1.14±.34. That posterior and this held-object loss test answer different questions and share the same source data. The empirical RMS improvement is consistent with a common interval stretch while this new split lacks the precision to distinguish it at the registered confidence criterion. Scaling emitted variability times by the same redshift factor would reproduce the arrival intervals identically. This comparison supplies no independent spatial measurement, absolute time scale, speed of light or gravitational coupling. A future independent population would need an emission-timescale calibration that fixes or predicts its redshift evolution before observer-frame durations are used.

[Source and licence](source-provenance.md) · [Frozen protocol](protocol.md) · [Per-object forecasts](forecasts.json) · [Held fitted times and errors](held_measurements.csv) · [Residuals and all intervals](scores.json) · [Figure](figure.svg) · [Clean replay](replay.log)
