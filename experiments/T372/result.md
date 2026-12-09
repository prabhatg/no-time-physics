# T372 · Equal mean rates with different Ramsey fringes

Of 36 issued trials, 12 returned sufficient records, 12 missed the link deadline and 12 exhausted storage. The candidate passed every channel on 12/12 returned and 12/36 issued. The rival passed 4/12 returned and 4/36 issued. Absolute tolerance 10⁻⁶ in each channel's units. The protocol includes calibration endpoints and null controls in the denominators. Duplicate settings with opposite marker polarity are retained even when polarity is inactive.

| Channel | Observed range | Worst signed candidate error | Worst signed rival error |
|---|---:|---:|---:|
| quadrature | -5.55111512e-17 to 2.22044605e-16 | -2.22044605e-16 (f0-p-0) | -2.22044605e-16 (f0-p-0) |
| signed_fringe | -0.983408081 to 1 | +2.77555756e-16 (f1-p-0) | +1.98340808 (f3-p-0) |

![Returned readings, candidate and rival](figure.svg)

A symmetric doublet with zero mean shift has in-phase fringe cos(theta); quadrature vanishes. The registered candidate survived this finite enumeration. A single line at the mean frequency returns unit visibility at every exposure. Both reduce to unit visibility at zero stored heat. The table and scores preserve agreements and signed discrepancies. The numerical benchmark is synthetic and shares the constitutive assumptions stated in the protocol.

**Overturning observation and next comparison.** A loss of fringe with conserved mean motivates a refocusing experiment that distinguishes static offsets from offsets changing during the exposure.

[Protocol and input scales](protocol.md) · [Frozen forecasts](forecast.csv) · [Raw measurements and errors](scores.csv) · [All issues](records.csv)
