# PROBE-0007 inputs · 18 sites, 144 ranged targets, target stage counts sealed

Simulated apparatus, issued after the design freeze `2604708c`. `site-records.json` holds the counter transfer and, per site, the two fiducial stage reads, the fourteen calibration launches (command, counter read, stage count), the published index 1 + r_k of the medium at three colours, the round-trip transit counts of the unit fiducial and of eight targets. No stage count of a target is here; they are sealed under `../commitments.json` (the stage dataset, hash `6c6296bb266a8efd56da1c23c70bd20cde7e413362ae827e20209bcbe4dfc226`). `../forecasts.json` holds Agent B's frozen forecasts and calls, produced by `../forecast.py` from this file alone.

## Units, sign and denominator

- Length: the surveyed fiducial unit of each site, outward positive from the home fiducial. Time: the unit of the T571 phase standard.
- Stage length = sign × (count − home count) / |unit count − home count|, per site. One stage read has variance 0.4433 counts².
- Times = counter read / 1993.8000 cycles per time unit (one stationary comparison, 9969 cycles in 5 time units, shared by all sites). One counter read has variance 2.4167 cycles². A transit count is a round trip; the rules use half of it.
- Ranging model supplied to every forecaster: round-trip transit of colour k to stage length l is 2 l (1 + f r_k)/c_light, with the density f hidden per site in the public range 0.3 to 0.7 and common to the fiducial and all targets of the site. The published index 1 + r_k carries 0.0005 common-mode and 0.0005 independent relative error, one draw per site.
- Issued: 144 targets and 252 calibration launches. A missing read is `null`. Targets without all three transits, which the three-colour rules cannot forecast: 9. Calibration launches dropped for a missing read: 7. Missing stage reads among the targets are part of the sealed dataset and will be counted at the reveal.

## Agent B's measurements, published before the reveal

Speeds are in site length units per time unit. The mechanical speed comes from the launches alone; the light speed from the unit fiducial's three-colour vacuum time alone.

| Site | Home, unit count | Mechanical speed | Light speed | Light over mechanical | Call | Targets without three transits |
|---|---:|---:|---:|---:|---|---:|
| W1 | 7425, 4144 | 0.9762 ± 0.0025 | 0.9772 ± 0.0013 | 1.0010 ± 0.0029 | none | 1 |
| W2 | 2973, -309 | 1.0020 ± 0.0033 | 0.9706 ± 0.0013 | 0.9687 ± 0.0035 | slower | 1 |
| W3 | 4597, 1317 | 0.9704 ± 0.0021 | 0.9513 ± 0.0013 | 0.9802 ± 0.0025 | slower | 0 |
| W4 | 3882, 600 | 1.0014 ± 0.0022 | 0.9982 ± 0.0014 | 0.9968 ± 0.0026 | none | 0 |
| W5 | 7796, 4515 | 0.9995 ± 0.0025 | 0.9594 ± 0.0012 | 0.9599 ± 0.0028 | slower | 0 |
| W6 | 5545, 2264 | 0.9776 ± 0.0023 | 0.9748 ± 0.0013 | 0.9972 ± 0.0028 | none | 0 |
| I1 | 2325, -956 | 0.9458 ± 0.0028 | 1.0106 ± 0.0419 | 1.0685 ± 0.0416 | none | 2 |
| I2 | 6649, 3367 | 1.0262 ± 0.0026 | 0.9959 ± 0.0436 | 0.9705 ± 0.0439 | none | 0 |
| I3 | 6595, 3314 | 1.0016 ± 0.0032 | 0.9453 ± 0.0342 | 0.9437 ± 0.0363 | none | 0 |
| I4 | 4335, 1053 | 0.9985 ± 0.0025 | 0.9815 ± 0.0393 | 0.9830 ± 0.0401 | none | 1 |
| I5 | 5513, 2232 | 0.9490 ± 0.0031 | 0.9204 ± 0.0364 | 0.9699 ± 0.0397 | none | 0 |
| I6 | 7084, 3803 | 0.9959 ± 0.0026 | 0.9725 ± 0.0389 | 0.9764 ± 0.0401 | none | 1 |
| Z1 | 2382, -900 | 1.0031 ± 0.0027 | 0.8707 ± 0.1691 | 0.8680 ± 0.1943 | none | 0 |
| Z2 | 3216, -66 | 0.9982 ± 0.0025 | unresolved | unresolved | none | 0 |
| Z3 | 7647, 4366 | 0.9783 ± 0.0030 | unresolved | unresolved | none | 1 |
| Z4 | 3528, 247 | 0.9780 ± 0.0024 | unresolved | unresolved | none | 0 |
| Z5 | 6316, 3033 | 0.9480 ± 0.0022 | unresolved | unresolved | none | 2 |
| Z6 | 4313, 1032 | 1.0016 ± 0.0024 | unresolved | unresolved | none | 0 |
