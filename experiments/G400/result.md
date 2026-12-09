# G400 · Calibrated impulse clock after feedback

new-material gave 0.77997573 in-phase contrast per issued launch; the registered competitor gave 0.84754315 (absolute difference 0.0675674).

Registered checks **passed**. Largest primary absolute error 5.55112e-16 in-phase contrast. Largest held-out competitor separation 0.0675674 in-phase contrast. The declared separation criterion was 0.0001 in-phase contrast or larger (strict >).

| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |
|---|---:|---:|---:|---:|---:|---:|
| neutral | 0.9520349 | 0.9520349 | 0.9520349 | 0.5285645 | 0.3125 | 0.1589355 |
| drive-A | 0.9326687 | 0.9326687 | 0.9521799 | 0.3250358 | 0.3851134 | 0.2898508 |
| drive-B | 0.9524788 | 0.9524788 | 0.9617974 | 0.5138216 | 0.2801686 | 0.2060098 |
| new-material | 0.7799757 | 0.7799757 | 0.8475431 | 0.3830486 | 0.3202373 | 0.296714 |

On new-material, the reduced funded reader with initial mask 5, 1 jumps and bit 0 admits phase values 0.4713284 and 0.9358968. The largest irreducible individual midpoint error on these preparations is 0.2322842. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

On new-material, the reduced funded reader with initial mask 9, 1 jumps and bit 0 admits rod values 4.2625 and 5.03. The largest irreducible individual midpoint error on these preparations is 0.38375. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

The four-hop all-contact regression returned 0 impulse units and 1 in-phase contrast, against the registered values 0 and 1.

A frozen kinetic exposure transfers to an independently coupled torsional clock under outcome-dependent pulses. The phase-space and mechanical couplings are specified.

Cross-instrument simulated ensemble forecast from a kinetic calibration. The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.

The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).
