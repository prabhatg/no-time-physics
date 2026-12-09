# T326 · Impulse-coupled phase clock on a thermal exchange chain

drive-A gave 0.94914094 in-phase contrast per issued launch; the registered competitor gave 0.89875809 (absolute difference 0.0503829).

Registered checks **failed**. Largest primary absolute error 0.0271415 in-phase contrast. Largest held-out competitor separation 0.0503829 in-phase contrast. The declared separation criterion was 0.001 in-phase contrast or larger (strict >).

| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |
|---|---:|---:|---:|---:|---:|---:|
| neutral | 0.95348 | 0.9509742 | 0.9522181 | 0.5175781 | 0.3476562 | 0.1347656 |
| drive-A | 0.9491409 | 0.9427055 | 0.8987581 | 0.5373647 | 0.3378258 | 0.1248095 |
| drive-B | 0.9479977 | 0.9438557 | 0.9094377 | 0.370813 | 0.3409123 | 0.2882747 |
| new-material | 0.7951008 | 0.8222422 | 0.7824615 | 0.5295883 | 0.4604899 | 0.009921831 |

On new-material, the reduced funded reader with initial mask 9, 3 jumps and bit -1 admits phase values 0.1304237 and 0.9358968. The largest irreducible individual midpoint error on these preparations is 0.4027366. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits rod values 4.2625 and 5.03. The largest irreducible individual midpoint error on these preparations is 0.38375. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

The ticking counter and torsional phase have identical single right-hop calibration. A shared count can miss cancellations and the mechanical lever on the other bonds. Separate restoring and lever laws are needed to predict the phase.

Cross-instrument simulated ensemble forecast from a kinetic calibration. The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.

The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).
