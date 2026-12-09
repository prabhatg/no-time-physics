# G426 · Which barrier does exponential work see?

drive-B gave 1 dimensionless per issued launch; the registered competitor gave 1 (absolute difference 1.11022e-16).

Registered checks **passed**. Largest primary absolute error 4.44089e-16 dimensionless. Largest held-out competitor separation 1.11022e-16 dimensionless. The declared separation criterion was 0 dimensionless (numerical agreement to 1e-9).

| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |
|---|---:|---:|---:|---:|---:|---:|
| neutral | 1 | 1 | 1 | 0.7905234 | 0.1 | 0.1094766 |
| drive-A | 1 | 1 | 1 | 0.7822115 | 0.1763805 | 0.04140807 |
| drive-B | 1 | 1 | 1 | 0.6239757 | 0.1726485 | 0.2033758 |
| new-material | 1 | 1 | 1 | 0.8168519 | 0.1698729 | 0.01327521 |

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits phase values 0.1304237 and 1. The largest irreducible individual midpoint error on these preparations is 0.4347881. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits rod values 4.2625 and 5.03. The largest irreducible individual midpoint error on these preparations is 0.38375. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

The four-hop all-contact regression returned 0 impulse units and 1 in-phase contrast, against the registered values 0 and 1.

Scaling the forward and reverse edge mobility together preserves Gibbs weights. Both competing generators therefore predict the same cyclic exponential-work identity.

Simulated population test of a local dynamics and calibration-equivalent alternative. The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.

The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).
