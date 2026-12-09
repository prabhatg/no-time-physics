# G364 · Lead time of light from the furthest mark

Can the recorder predict how much earlier the first furthest-mark signal reaches home than the carrier?

The full-history evaluator gives **0.5572226 to 17.48111 time** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 5.234833 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 2.169386 to 3.823236 |
| Paid occupied count | 3.487074 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 1.061277 to 3.683493 |
| Paid ordered prefix | 0.06628263 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.3502743 to 3.306836 |

The widest paid-count interval occurs in case 7, record `15.4.1.11`. The funded swap words `000101000001100` and `000001100010100` give 8.417300752108 and 15.39144947671 time. Their separation is 6.974149, giving a minimax error of 3.487074 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 5.329071e-14. The largest discrepancy between a frozen issued forecast and its scored signal is 4.614087e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
