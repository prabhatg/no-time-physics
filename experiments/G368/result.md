# G368 · Energy left in two electrical modes

Can a reader predict the retained field energy to 0.01 after source work?

The full-history evaluator gives **0 to 5.031615 energy** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 1.014939 | 8/8 | 71.38% to 94.96% | 30.76% to 88.74% | 0.369961 to 1.439595 |
| Paid occupied count | 0.6608484 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.2642695 to 1.439595 |
| Paid ordered prefix | 0.4106634 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.03567876 to 1.251397 |

The widest paid-count interval occurs in case 4, record `11.2.1.7`. The funded swap words `00000000110` and `00000110000` give 3.001737207368 and 4.323433993574 energy. Their separation is 1.321697, giving a minimax error of 0.6608484 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 3.552714e-15. The largest discrepancy between a frozen issued forecast and its scored signal is 4.352074e-13. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
