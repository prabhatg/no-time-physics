# PROBE-0005 inputs · 18 sites, 540 launches, held-out stage counts sealed

Simulated apparatus, issued after the design freeze `c7743781`. `launch-records.json` holds the counter transfer and, per site, the two fiducial reads, the 14 calibration launches (command, counter read, stage count) and the 16 held-out launches (command, counter read). No stage count of a held-out launch is here; they are sealed under `../commitments.json` (the stage dataset, hash `6a0f3e31a9dfd7a553c3c51120b81a1be67cc61c51c9e0de59e43e95a64b8076`). `../forecasts.json` holds Agent B's frozen forecasts, calls and impulse table, produced by `../forecast.py` from this file alone.

## Units, sign and denominator

- Length: the surveyed fiducial unit of each site. Outward from the home fiducial is positive. Time: the unit of the T571 phase standard (3 rad per unit).
- Stage length of a launch = sign × (count − home count) / |unit count − home count|, per site, from the table below. One stage read has variance 0.36 + 1/12 = 0.4433 counts².
- Reunion interval of a launch = counter read / 2036.0000 cycles per time unit. The rate comes from one stationary comparison, 10180 cycles in 5 time units, and is shared by every site; its relative standard error is 1.53e-04. One counter read has variance 1.5² + 2/12 = 2.4167 cycles², i.e. 0.00076 time units of standard error.
- Issued: 252 calibration and 288 held-out launches. A missing read is `null`. Calibration launches dropped for a missing read: 9. Held-out launches with no counter read, which the candidate cannot forecast: 8. Missing stage reads among the held-out launches are part of the sealed dataset and will be counted at the reveal. Every issued launch stays in the denominator.

## Agent B's measurements, published before the reveal

Impulse per unit mass K/M is in site length units per time unit, as the calibration mean of each command class in the order 00, 10, 01, 11. The force-to-mass ratio a is in site length units per time unit squared. The drive entry is the call from counters alone on the last six pulse launches, with the estimated pulse-gain ratio.

| Site | Home, unit count | Sign × pitch | a | c | Call against c = 1 | K/M by command class | Drive | Dropped calibration, held-out without counter |
|---|---:|---:|---:|---:|---|---:|---|---:|
| R1 | 4815, 1552 | -1 × 0.00030647 | 1.1817 ± 0.0009 | 1.0009 ± 0.0029 | none | 0.1490, 1.4156, 1.3248, 2.5911 | raised × 1.0703 | 0, 0 |
| R2 | 2175, -1088 | -1 × 0.00030647 | 0.9577 ± 0.0006 | 0.9988 ± 0.0024 | none | 0.1429, 1.3136, 1.3588, 2.5306 | none | 0, 0 |
| R3 | 3227, -37 | -1 × 0.00030637 | 0.9475 ± 0.0006 | 1.0311 ± 0.0025 | higher | 0.1521, 1.3362, 1.3856, 2.5689 | none | 1, 2 |
| R4 | 7293, 4029 | -1 × 0.00030637 | 0.9392 ± 0.0006 | 1.0140 ± 0.0025 | higher | 0.1451, 1.3930, 1.2640, 2.5107 | none | 1, 1 |
| R5 | 6229, 2964 | -1 × 0.00030628 | 0.8823 ± 0.0005 | 1.0023 ± 0.0022 | none | 0.1439, 1.3267, 1.3154, 2.4975 | lowered × 0.9489 | 0, 0 |
| R6 | 2955, -309 | -1 × 0.00030637 | 1.2108 ± 0.0011 | 0.9849 ± 0.0031 | lower | 0.1510, 1.2826, 1.3868, 2.5169 | raised × 1.0365 | 1, 0 |
| M1 | 2230, -1035 | -1 × 0.00030628 | 0.8949 ± 0.0013 | 1.0322 ± 0.0132 | none | 0.1021, 0.5631, 0.5970, 1.0568 | lowered × 0.9732 | 2, 0 |
| M2 | 8099, 4837 | -1 × 0.00030656 | 1.1851 ± 0.0025 | 0.9647 ± 0.0184 | none | 0.0950, 0.5388, 0.5066, 0.9544 | none | 0, 0 |
| M3 | 3246, -16 | -1 × 0.00030656 | 1.1817 ± 0.0023 | 0.9736 ± 0.0161 | none | 0.0944, 0.5557, 0.5452, 1.0104 | lowered × 0.9413 | 0, 1 |
| M4 | 8433, 5169 | -1 × 0.00030637 | 1.1594 ± 0.0021 | 0.9601 ± 0.0135 | none | 0.1067, 0.5967, 0.5724, 1.0607 | none | 0, 2 |
| M5 | 8407, 5143 | -1 × 0.00030637 | 1.0859 ± 0.0021 | 0.9745 ± 0.0170 | none | 0.1040, 0.5700, 0.5094, 0.9754 | raised × 1.0693 | 1, 0 |
| M6 | 3350, 87 | -1 × 0.00030647 | 1.2097 ± 0.0024 | 1.0143 ± 0.0177 | none | 0.0986, 0.5505, 0.5653, 1.0147 | none | 0, 0 |
| N1 | 7555, 4291 | -1 × 0.00030637 | 0.9310 ± 0.0135 | unresolved | none | 0.0458, 0.1730, 0.1552, 0.2846 | none | 1, 0 |
| N2 | 5364, 2100 | -1 × 0.00030637 | 0.9035 ± 0.0116 | unresolved | none | 0.0468, 0.1728, 0.1650, 0.2937 | lowered × 0.9495 | 0, 0 |
| N3 | 6994, 3729 | -1 × 0.00030628 | 1.0518 ± 0.0149 | unresolved | none | 0.0517, 0.1781, 0.1706, 0.2944 | none | 1, 1 |
| N4 | 7339, 4074 | -1 × 0.00030628 | 0.9094 ± 0.0122 | unresolved | none | 0.0460, 0.1716, 0.1642, 0.2911 | none | 1, 1 |
| N5 | 2229, -1035 | -1 × 0.00030637 | 1.0112 ± 0.0141 | unresolved | none | 0.0511, 0.1707, 0.1789, 0.3019 | lowered × 0.9454 | 0, 0 |
| N6 | 8817, 5553 | -1 × 0.00030637 | 0.9794 ± 0.0131 | unresolved | none | 0.0464, 0.1735, 0.1663, 0.2908 | raised × 1.0804 | 0, 0 |

Shared covariance: for every site `../forecasts.json` gives the covariance of (a, β = 1/c², zero offset) under `fit.parameter_covariance`, the forecast covariance of its held-out launches, and K/M with its standard error for each held-out launch. The stage zero and pitch of a site are shared by all of its launches and are carried by the fitted zero offset and by a; the counter rate is shared by all sites and adds 1.53e-04 in quadrature to the relative error of every c.
