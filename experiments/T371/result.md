# T371 · Can reversing a thermal clock shift isolate the common rate?

Of 36 issued trials, 12 returned sufficient records, 12 missed the link deadline and 12 exhausted storage. The candidate passed every channel on 12/12 returned and 12/36 issued. The rival passed 4/12 returned and 4/36 issued. Absolute tolerance 10⁻⁶ in each channel's units. The protocol includes calibration endpoints and null controls in the denominators. Duplicate settings with opposite marker polarity are retained even when polarity is inactive.

| Channel | Observed range | Worst signed candidate error | Worst signed rival error |
|---|---:|---:|---:|
| mean_rate | 0.979293824 to 0.980774558 | +2.22044605e-16 (f3-p-0) | +0.047027852 (f4-p-0) |
| odd_rate | 0 to 0.047027852 | +3.33066907e-16 (f4-p-0) | -0.047027852 (f4-p-0) |

![Returned readings, candidate and rival](figure.svg)

The mean restores the mechanical clock's lapse. Maximal individual species disagreement changes sign under sensitivity reversal. The registered candidate survived this finite enumeration. An even thermal susceptibility agrees at zero stored heat but shifts the mean and suppresses the odd component. The table and scores preserve agreements and signed discrepancies. The numerical benchmark is synthetic and shares the constitutive assumptions stated in the protocol.

**Overturning observation and next comparison.** Ask if identical mean clock shifts guarantee the same interferometer visibility for an unresolved two-site ensemble.

[Protocol and input scales](protocol.md) · [Frozen forecasts](forecast.csv) · [Raw measurements and errors](scores.csv) · [All issues](records.csv)
