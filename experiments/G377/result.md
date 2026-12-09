# G377 · Cyclic exponential-work identity

Does the exponentially weighted work average equal one on each prescribed route?

The full-history evaluator gives **-2.220446e-16 to 0 dimensionless residual** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 2.220446e-16 | 0/8 | 71.38% to 94.96% | 71.38% to 94.96% | -1.945944e-16 to -3.771355e-18 |
| Paid occupied count | 2.220446e-16 | 0/8 | 46.92% to 94.55% | 46.92% to 94.55% | -1.932666e-16 to -3.771355e-18 |
| Paid ordered prefix | 2.220446e-16 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | -1.796888e-16 to 0 |

Across this grid, the maximum spread of latent readings sharing a funded paid-count record is 2.220446e-16 dimensionless residual. The interval files retain 13 significant digits.

The largest full-history discrepancy between the two numerical evaluations is 2.220446e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 1.945944e-16. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
