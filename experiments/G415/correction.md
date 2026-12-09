# G415 · Summary serialization correction

The initial protocol, numerical predictions and evaluator are in scoped commit `5e2d8e9f45c3139b7d2eb1c091699c3aeee1086f`. On the first T353 scoring attempt the program wrote both CSV tables and then stopped while saving the summary. Python's JSON encoder rejected the NumPy `int64` returned by summing the candidate and competitor failure masks. The thresholds and the masks themselves had already been evaluated.

The reporting amendment converts those two totals to ordinary Python integers at serialization. The physical evolution, raw outputs, forecast, comparator, target and scoring formulas are identical. This software correction was recorded before the score was resumed. The first batch attempt halted before scoring this study; its results were first produced with the reporting amendment.
