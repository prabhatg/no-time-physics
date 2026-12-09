# T364 · Barrier-sensitive relaxation under spectator shielding

drive-A gave 0.71620057 excitation probability per issued launch; the registered competitor gave 0.82450055 (absolute difference 0.1083).

Registered checks **passed**. Largest primary absolute error 1.11022e-16 excitation probability. Largest held-out competitor separation 0.1083 excitation probability. The declared separation criterion was 0.0001 excitation probability or larger (strict >).

| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |
|---|---:|---:|---:|---:|---:|---:|
| neutral | 0.5 | 0.5 | 0.5 | 0.7923902 | 0.1 | 0.1076098 |
| drive-A | 0.7162006 | 0.7162006 | 0.8245006 | 0.7962684 | 0.1766476 | 0.02708403 |
| drive-B | 0.4055882 | 0.4055882 | 0.3615211 | 0.5878276 | 0.1488373 | 0.2633351 |
| new-material | 0.5143868 | 0.5143868 | 0.5220569 | 0.8202142 | 0.1724803 | 0.007305461 |

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits phase values 0.1304237 and 1. The largest irreducible individual midpoint error on these preparations is 0.4347881. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

On new-material, the reduced funded reader with initial mask 5, 2 jumps and bit -1 admits rod values 4.2625 and 5.03. The largest irreducible individual midpoint error on these preparations is 0.38375. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.

The four-hop all-contact regression returned 0 impulse units and 1 in-phase contrast, against the registered values 0 and 1.

The calibrated barrier acts only when a third site flanks the exchanging bond. Population dynamics provide a check independent of the jump counter.

Simulated population test of a local dynamics and calibration-equivalent alternative. The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.

The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).

## Approach to equilibrium in a held field

For each case the first integer sweep within half the initial difference from Gibbs equilibrium is measured on the direct right-site reader. One sweep comprises three externally ordered bond exposures. No time-per-sweep calibration is supplied. [Transient populations](relaxation.csv)

|Case|Observed half-response sweeps|Rival half-response sweeps|Max candidate error|Final Gibbs discrepancy|
|---|---:|---:|---:|---:|
|neutral|0|0|2.22e-16|2.22e-16|
|drive-A|1|1|6.661e-15|5.218e-15|
|drive-B|2|1|3.775e-15|2.442e-15|
|new-material|1|1|6.328e-15|7.105e-15|
