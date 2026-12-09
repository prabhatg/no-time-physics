# G375 · Heat absorbed from the bath over the route

Does a paid local record resolve bath heat and close the mean first-law ledger?

The full-history evaluator gives **-0.6800735 to 0 energy** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.08063059 | 8/8 | 71.38% to 94.96% | 30.88% to 88.74% | -0.295638 to -0.104825 |
| Paid occupied count | 0.07374489 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.2945614 to -0.05167084 |
| Paid ordered prefix | 0.02537649 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.2473492 to -0.01674365 |

The widest paid-count interval occurs in case 4, record `13.2.1.9`. The funded swap words `0000000010100` and `0001010000000` give -0.5309235972533 and -0.3834338205487 energy. Their separation is 0.1474898, giving a minimax error of 0.07374489 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 2.220446e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.762857e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
