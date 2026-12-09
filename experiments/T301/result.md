# T301 · Home minus moving clock duration

Can the recorded local history predict the reunion deficit within 0.01 time units?

The full-history evaluator gives **0.3635132 to 4.925395 time** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.05199673 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 0.9905862 to 1.977839 |
| Paid occupied count | 0.03092084 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.6350094 to 1.970682 |
| Paid ordered prefix | 0.009837579 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.3299039 to 1.861337 |

The widest paid-count interval occurs in case 6, record `11.2.1.6`. The funded swap words `00110000000` and `00000000110` give 3.162899964665 and 3.224741650857 time. Their separation is 0.06184169, giving a minimax error of 0.03092084 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.421085e-14. The largest discrepancy between a frozen issued forecast and its scored signal is 4.936052e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
