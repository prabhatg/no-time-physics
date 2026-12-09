# T370 · One pressure calibration across two clocks, a charged oscillator and a loaded ruler

Of 36 issued trials, 12 returned sufficient records, 12 missed the link deadline and 12 exhausted storage. The candidate passed every channel on 4/12 returned and 4/36 issued. The rival passed 4/12 returned and 4/36 issued. Absolute tolerance 10⁻⁶ in each channel's units. The protocol includes calibration endpoints and null controls in the denominators. Duplicate settings with opposite marker polarity are retained even when polarity is inactive.

| Channel | Observed range | Worst signed candidate error | Worst signed rival error |
|---|---:|---:|---:|
| exterior_rate | 0.968742246 to 0.968742246 | +0 (f0-p-0) | +0 (f0-p-0) |
| loaded_span | 3 to 3.05194805 | -4.4408921e-16 (f1-p-0) | +0.0363636364 (f4-p-0) |
| loop_rad | 4.77048956e-19 to 0.2464 | +2.77555756e-17 (f0-p-0) | +0.17248 (f4-p-0) |
| ramsey_rate | 0.979293824 to 1.02677477 | -0.047027852 (f4-p-0) | -0.0460002095 (f4-p-0) |
| stage_mark | 4.33680869e-19 to 0.224 | +5.55111512e-17 (f1-p-0) | +0.1568 (f4-p-0) |
| torsion_rate | 0.979293955 to 0.98077469 | -1.31373651e-07 (f0-p-0) | +0.00102751149 (f4-p-0) |

![Returned readings, candidate and rival](figure.svg)

Both normalized clock rates equal the static lapse ratio at the displaced stage. The loop carries phase proportional to the signed piston stroke; the material extension follows the separate dead-weight calibration. The registered candidate encountered a counterexample in the full-channel transfer test. A partition-blind common-pressure model uses the radiation calibration for every split. It gives exactly the same predictions at the pure-radiation calibration. The table and scores preserve agreements and signed discrepancies. The numerical benchmark is synthetic and shares the constitutive assumptions stated in the protocol.

**Overturning observation and next comparison.** If the two clock rates split with correct stage, phase and length, reverse the thermal susceptibility of the transition while retaining the exterior reference and force calibration.

[Protocol and input scales](protocol.md) · [Frozen forecasts](forecast.csv) · [Raw measurements and errors](scores.csv) · [All issues](records.csv)
