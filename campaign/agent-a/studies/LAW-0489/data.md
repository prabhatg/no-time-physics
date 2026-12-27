# Data and transfer

[Report](README.md) · [Decision record](gate.md) · [Inputs](data.csv) · [Score](score.py) · [Score log](score.log) · [Physical audit](physical-audit.md)

**Not blind.** I knew before scoring that these measurements are reported to agree with special relativity. They are held out only in the sense that none fixed the constant. Every number came from a text retrieval of the cited source or of a paper that tabulates it. I did not open the PDFs of the journal versions.

## Calibration

|Instrument|Reading|Source|
|---|---|---|
|⁷Li⁺ at .338 c, two laser beams|Product of beam frequencies over product of rest frequencies, minus one: (1.5 ± 2.3) × 10⁻⁹|Botermann and others 2014, arXiv:1409.7951|

This is ρ² − 1 for an optical clock. It was used in LAW-0488, where it fixed the constant to (−1.2 ± 1.8) × 10⁻⁸ of unity. Its erratum, Phys. Rev. Lett. 114, 239902, is still unread. The predictions below are exact zeros. The fitted constant enters them only through rate factors, where its error is far below every reading's, and it cancels in λ.

## Held-out readings

The frozen rule: each reading passes within two combined standard errors of the prediction, and the transfer passes only if all do.

|Reading|How it is formed|Value|z|
|---|---|---|---|
|Gyroscope, electron|Anomaly from free precession near 100 keV, 1 159 657.7(3.5) × 10⁻⁹ (Wesley and Rich 1971), minus the trap value 1 159 652.180 59(13) × 10⁻⁹ (Fan and others 2023), divided by (γ − 1)/γ = .1637|1 − λ = (3.4 ± 2.1) × 10⁻⁸|+1.58|
|Gyroscope, muon|World average 116 592 071.5(14.5) × 10⁻¹¹ minus Standard Model 116 592 033(62) × 10⁻¹¹, divided by .9659|1 − λ = (4.0 ± 6.6) × 10⁻¹⁰|+.60|
|Weak clock, μ⁺|Flight lifetime over γ = 29.327, 2.1966(20) µs (Bailey and others), against 2.196 980 3(22) µs at rest (MuLan)|(−1.7 ± 9.1) × 10⁻⁴|−.19|
|Weak clock, μ⁻|2.1948(10) µs against 2.196 998(31) µs (MuCap, corrected for capture)|(−10.0 ± 4.6) × 10⁻⁴|−2.20|
|Mass|One minus mass change times c² over γ-ray energy (Rainville and others 2005)|(−1.4 ± 4.4) × 10⁻⁷|−.32|
|Ruler|Rotating crossed resonators in fused silica (Herrmann and others 2009)|(4 ± 8) × 10⁻¹²|+.50|
|Relay|Speed of γ rays from π⁰ near 6 GeV (Alväger and others 1964)|(−3 ± 13) × 10⁻⁵|−.23|

**Six of seven pass. The transfer fails as frozen.** A limit with no stated standard error, below 2 × 10⁻⁹ from binary pulsars (Brecher 1977), is consistent and not scored.

## The reading that missed

* The lifetime in flight is the more precise of the two charges, .046% against .091%.
* A free negative muon's lifetime at rest has not been measured. MuCap stops muons in hydrogen and subtracts a calculated capture rate. Taking the positive muon's rest value instead, which assumes the two charges decay alike, gives −2.18.
* The two flight values differ by .80 standard errors. The source table gives their average as (−8.3 ± 4.1) × 10⁻⁴.
* Muons lost from the ring before they decay shorten the apparent lifetime. The experiment corrected for losses. A residual would have the sign seen.
* Among seven true readings, at least one misses a two-standard-error gate with probability .278. The chance of one reading this far out is .028, and .196 after multiplying by seven.

This is a failed gate. It is not evidence for a new effect. It does name the one place among these instruments where the margin is thin: a clock that runs on the weak interaction, at γ = 29.

## Rivals

|Rival|Reading|Prediction|Natural log of likelihood ratio for the exchange rule|
|---|---|---|---|
|Commuting boosts, λ = 0|Electron gyroscope|1 − λ = 1|1.1 × 10¹⁵|
|Commuting boosts|Muon gyroscope|1 − λ = 1|1.2 × 10¹⁸|
|Absolute counters|μ⁺ lifetime|−.9659|5.6 × 10⁵|
|Absolute counters|μ⁻ lifetime|−.9659|2.2 × 10⁶|
|Absolute counters, no inertia of energy|Mass|1|2.6 × 10¹²|
|Emission carriers|Relay|1|3.0 × 10⁷|
|Fixed spacetime|All|Same as the exchange rule|0|
|Medium with a free rate for each kind of clock|All clock readings|None|Not defined|

The last rival can absorb the muon reading by giving weak-decay clocks a rate of 1.001 at γ = 29. It then predicts nothing until a second weak clock is measured. That is the test proposed for LAW-0490.

## Caveats on the inputs

* **Electron energy.** The abstract of Wesley and Rich gives 100 keV. Newman and others give 110 keV for the same comparison. At 110 keV the value is (3.1 ± 2.0) × 10⁻⁸ and z is unchanged.
* **A possible later correction.** I recall, and did not retrieve, a 1972 correction by Granger and Ford that lowers the free-precession anomaly by about 1 × 10⁻⁹. If it applies, the reading becomes (2.8 ± 2.1) × 10⁻⁸ at 1.29 standard errors. It passes either way. A reviewer should settle which value stands.
* **Muon ring.** The Standard Model value is the 2025 White Paper number as reported by CERN Courier. The reading is conditional on it. The rate factor 29.303 is the one at which electric focusing drops out.
* **Ruler.** The published combination is β + δ − ½ in the test theory of Mansouri and Sexl with v = 370 km/s. I map it to the carrier mismatch of forecast 6 at first order and have not resolved the sign.
* **Mass.** Already cited in LAW-0450 and LAW-0451. It is not new to this record.
* **Shared calibration.** Every rate factor was computed with standard kinematics from a momentum, an orbit frequency or an accelerating voltage. Agreement therefore tests consistency between instruments. It is not enforced by the calibration, because the anomaly at rest, the rest lifetime and the rest frequencies are measured separately.
