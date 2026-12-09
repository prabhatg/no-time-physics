# G362 · Signed displacement of the marked endpoint

Can the reader recover the sign and magnitude of the endpoint shift relative to the initial specimen?

The full-history evaluator gives **-0.123 to 0.494 length change** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.123 | 8/8 | 71.38% to 94.96% | 38.22% to 88.74% | 0.1281882 to 0.2046515 |
| Paid occupied count | 0.082 | 6/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.1281882 to 0.2081074 |
| Paid ordered prefix | 9.922618e-15 | 0/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.09939119 to 0.2068745 |

The widest paid-count interval occurs in case 7, record `15.4.1.11`. The funded swap words `000001100010100` and `000101000001100` give -0.123 and 0.04100000000001 length change. Their separation is 0.164, giving a minimax error of 0.082 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 1.065814e-14. The largest discrepancy between a frozen issued forecast and its scored signal is 3.608225e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
