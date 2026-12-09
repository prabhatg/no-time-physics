# T353 · Summary serialization correction

The initial protocol, numerical predictions and evaluator are in scoped commit `f1a3542a163c72b1ecf41f1ad9088ab87f81bbfd`. On the first T353 scoring attempt the program wrote both CSV tables and then stopped while saving the summary. Python's JSON encoder rejected the NumPy `int64` returned by summing the candidate and competitor failure masks. The thresholds and the masks themselves had already been evaluated.

The reporting amendment converts those two totals to ordinary Python integers at serialization. The physical evolution, raw outputs, forecast, comparator, target and scoring formulas are identical. This software correction was recorded before the score was resumed. The [original paths](failed-attempt/paths.csv), [original signed scores](failed-attempt/scores.csv) and [exception reproduced from the untouched freeze](failed-attempt/stderr.txt) are preserved. A clone of the original freeze produced byte-identical raw tables.
