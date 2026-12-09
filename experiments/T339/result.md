# T339 · Work identity corrected for the measured bit

new-material gave 1 dimensionless per issued launch; the registered competitor gave 1.0979768 (absolute difference 0.0979768).

Registered checks **passed**. Largest primary absolute error 2.22045e-16 dimensionless. Largest held-out competitor separation 0.0979768 dimensionless. The declared separation criterion was 0.0001 dimensionless or larger (strict >).

| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |
|---|---:|---:|---:|---:|---:|---:|
| neutral | 1 | 1 | 1 | 0.5285645 | 0.3125 | 0.1589355 |
| drive-A | 1 | 1 | 1.058833 | 0.3464895 | 0.3636873 | 0.2898231 |
| drive-B | 1 | 1 | 1.005268 | 0.6231389 | 0.2792947 | 0.09756639 |
| new-material | 1 | 1 | 1.097977 | 0.4592753 | 0.2092795 | 0.3314452 |

On new-material, the reduced funded reader with initial mask 5, 1 jumps and bit 0 admits phase values 0.4713284 and 0.9358968. The largest irreducible individual midpoint error on these preparations is 0.2322842. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

On new-material, the reduced funded reader with initial mask 9, 1 jumps and bit 0 admits rod values 4.2625 and 5.03. The largest irreducible individual midpoint error on these preparations is 0.38375. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

The four-hop all-contact regression returned 0 impulse units and 1 in-phase contrast, against the registered values 0 and 1.

The comparator uses exp(−βW) alone. The feedback-corrected exponential weight includes the ratio of the measured-bit likelihood to its issued marginal.

Simulated population test of a local dynamics and calibration-equivalent alternative. The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.

The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).
