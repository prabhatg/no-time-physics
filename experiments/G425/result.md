# G425 · Elastic readout of the spectator barrier

drive-B gave 4.4323403 length units per issued launch; the registered competitor gave 4.472598 (absolute difference 0.0402576).

Registered checks **passed**. Largest primary absolute error 1.77636e-15 length units. Largest held-out competitor separation 0.0402576 length units. The declared separation criterion was 1e-05 length units or larger (strict >).

| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |
|---|---:|---:|---:|---:|---:|---:|
| neutral | 4 | 4 | 4 | 0.7917258 | 0.1 | 0.1082742 |
| drive-A | 4.264207 | 4.264207 | 4.263891 | 0.776201 | 0.2079013 | 0.01589772 |
| drive-B | 4.43234 | 4.43234 | 4.472598 | 0.6769453 | 0.181082 | 0.1419727 |
| new-material | 4.746101 | 4.746101 | 4.716603 | 0.8221954 | 0.1762387 | 0.001565961 |

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits phase values 0.1304237 and 1. The largest irreducible individual midpoint error on these preparations is 0.4347881. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits rod values 4.2625 and 5.03. The largest irreducible individual midpoint error on these preparations is 0.38375. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

The four-hop all-contact regression returned 0 impulse units and 1 in-phase contrast, against the registered values 0 and 1.

Spectator inhibition changes the terminal occupation distribution, and hence the independently calibrated mechanical span. Length units and stiffness remain inputs.

Cross-instrument simulated ensemble forecast from a kinetic calibration. The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.

The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).
