# G358 · Small-tilt transfer and aligned symmetry control

Does a 0.03-rad tilt remain within 0.01 in both components on the new paths, with zero aligned residual?

The full-history evaluator gives **1.110223e-16 to 0.00086649 quadrature error** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.0002399552 | 0/8 | 71.38% to 94.96% | 71.38% to 94.96% | 0.0001111864 to 0.000470166 |
| Paid occupied count | 0.0002352419 | 0/8 | 46.92% to 94.55% | 46.92% to 94.55% | 8.769676e-05 to 0.0004696066 |
| Paid ordered prefix | 1.866664e-05 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 3.046315e-05 to 0.0004371234 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give 0.0003675578853478 and 0.0008380416017358 quadrature error. Their separation is 0.0004704837, giving a minimax error of 0.0002352419 for this record. Its half-span remains within the registered 0.01 tolerance.

The largest full-history discrepancy between the two numerical evaluations is 1.776357e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 2.668222e-16. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
