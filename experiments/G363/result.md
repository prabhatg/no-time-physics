# G363 · Collected target recoil energy

Can the reader recover the energy carried off by the finite targets?

The full-history evaluator gives **4.594218e-31 to 0.06749139 energy** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 5.273559e-15 | 0/8 | 71.38% to 94.96% | 71.38% to 94.96% | 0.007163481 to 0.02106334 |
| Paid occupied count | 5.273559e-15 | 0/8 | 46.92% to 94.55% | 46.92% to 94.55% | 0.007163481 to 0.01594378 |
| Paid ordered prefix | 5.273559e-15 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.003453595 to 0.01594378 |

Across this grid, the maximum spread of latent readings sharing a funded paid-count record is 1.000589e-14 energy. The interval files retain 13 significant digits.

The largest full-history discrepancy between the two numerical evaluations is 5.689893e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.368034e-15. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
