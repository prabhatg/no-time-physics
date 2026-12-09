# T310 · Electron-to-muon appearance on the finite specimen

Does a paid count identify the returned muon-flavor probability to 0.01?

The full-history evaluator gives **0.007333007 to 0.6878196 probability** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.265917 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 0.09692433 to 0.2264059 |
| Paid occupied count | 0.2288309 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.09271716 to 0.1812049 |
| Paid ordered prefix | 0.08148096 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.05439809 to 0.1812049 |

The widest paid-count interval occurs in case 7, record `15.4.1.11`. The funded swap words `000101000001100` and `000110001010000` give 0.1684188952414 and 0.6260807396976 probability. Their separation is 0.4576618, giving a minimax error of 0.2288309 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 5.329071e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 4.635181e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
