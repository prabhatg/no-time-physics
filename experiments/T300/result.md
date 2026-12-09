# T300 · Proper duration with finite recoil targets

Do the paid records fix the sum of moving-clock intervals once momentum persists between encounters?

The full-history evaluator gives **1.193709 to 24.48965 proper time** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.348221 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 4.467755 to 9.875852 |
| Paid occupied count | 0.2200592 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 2.735039 to 9.837594 |
| Paid ordered prefix | 0.0761202 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 1.310131 to 9.05456 |

The widest paid-count interval occurs in case 6, record `15.6.1.9`. The funded swap words `000011011000110` and `001100110110000` give 23.98339946571 and 24.42351781476 proper time. Their separation is 0.4401183, giving a minimax error of 0.2200592 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 7.105427e-14. The largest discrepancy between a frozen issued forecast and its scored signal is 4.7784e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
