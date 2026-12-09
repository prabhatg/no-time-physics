# T307 · Fringe of a voltage-sensitive clock

Does the retained record preserve the phase accumulated while the line rings?

The full-history evaluator gives **-0.9999999 to 0.9758974 cosine** over all histories that returned home in the eight fixed preparations. These are the physical model readings before terminal funding. The table measures how accurately each available record can identify that reading. For a residual observable, its size measures physical disagreement and the midpoint error measures uncertainty about that disagreement.

| Reader | Worst funded midpoint error | Preparations with error above 0.01 | Funded probability per launch | Guaranteed probability per launch | Issued signal |
|---|---:|---:|---|---|---|
| Basic counters | 0.09319388 | 8/8 | 71.38% to 94.96% | 44.53% to 88.74% | -0.1170201 to 0.6252044 |
| Paid occupied count | 0.08625832 | 7/8 | 46.92% to 94.55% | 37.85% to 94.55% | 0.06569436 to 0.6316173 |
| Paid ordered prefix | 0.0101531 | 1/8 | 27.68% to 94.55% | 27.68% to 94.55% | 0.1118234 to 0.6921878 |

The widest paid-count interval occurs in case 3, record `9.2.1.5`. The funded swap words `000000110` and `001100000` give -0.2538339834542 and -0.08131734993117 cosine. Their separation is 0.1725166, giving a minimax error of 0.08625832 for this record. This pair rules out an individual 0.01 guarantee.

The largest full-history discrepancy between the two numerical evaluations is 5.551115e-16. The largest discrepancy between a frozen issued forecast and its scored signal is 4.990452e-14. A missed launch or unfunded read contributes zero to the issued signal and cannot qualify as a guaranteed reading. Intervals and probability ranges are tabulated separately for each preparation.

[Frozen protocol and supplied scales](protocol.md) · [Forecasts](forecast.csv) · [Record intervals](intervals.csv) · [Scores by preparation](scores.csv) · [All launch histories](paths.csv) · [Figure](figure.svg) · [Replay](README.md)
