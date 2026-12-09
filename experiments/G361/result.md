# G361 · Error after transferring the empty acoustic calibration

Does the matched-mark empty echo-to-length calibration transfer with signed residual within ±0.01?

The full-history evaluator gives **-0.7429814 to 0.1504622 signed length** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.3723122 | 8/8 | 71.38% to 94.96% | 38.22% to 88.74% | -0.3601241 to -0.01237067 |
| Paid occupied count | 0.2558545 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | -0.3601241 to -0.01229519 |
| Paid ordered prefix | 0.02250503 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | -0.2752816 to -0.01264765 |

The widest paid-count interval occurs in case 6, record `15.2.1.7`. The funded swap words `000010010000000` and `000000100100000` give -0.5941621426889 and -0.08245308790205 signed length. Their separation is 0.5117091, giving a minimax error of 0.2558545 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 2.309264e-14. The largest discrepancy between a frozen issued forecast and its scored signal is 5.132006e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
