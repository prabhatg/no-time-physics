# T373 · Does the measured heat-induced loss refocus?

Of 36 issued trials, 12 returned sufficient records, 12 missed the link deadline and 12 exhausted storage. The candidate passed every channel on 12/12 returned and 12/36 issued. The rival passed 8/12 returned and 8/36 issued. Absolute tolerance 10⁻⁶ in each channel's units. The protocol includes calibration endpoints and null controls in the denominators. Duplicate settings with opposite marker polarity are retained even when polarity is inactive.

| Channel | Observed range | Worst signed candidate error | Worst signed rival error |
|---|---:|---:|---:|
| echo_inphase | -0.983408081 to 1 | -1.66533454e-16 (f1-m-0) | +1.98340808 (f3-m-0) |

![Returned readings, candidate and rival](figure.svg)

Echo reads the signed phase difference between the two exposures. It recovers unity for a retained offset but can fall below zero for a flipped one. The registered candidate survived this finite enumeration. An always-static inhomogeneous broadening model predicts perfect recovery after fitting the static calibration. The table and scores preserve agreements and signed discrepancies. The numerical benchmark is synthetic and shares the constitutive assumptions stated in the protocol.

**Overturning observation and next comparison.** Change the generator axis during the second exposure to test whether matching scalar phase totals suffices.

[Protocol and input scales](protocol.md) · [Frozen forecasts](forecast.csv) · [Raw measurements and errors](scores.csv) · [All issues](records.csv)
