# Reporting corrections in six scoped histories

The archive verifier found one edited source file between the frozen forecast and the result commit for each study listed below. We checked out each original freeze from its own Git bundle and ran its archived replay command. All six stopped at JSON serialization after writing their numerical tables. In every case the frozen forecast, path readings and signed scores matched the corrected archive byte for byte. The same numerical comparisons and verdicts apply before and after the reporting correction.

| Study | Scoped freeze | Reporting fix | Corrected result |
|---|---|---|---|
| T353 | `f1a3542` | `52a3ab2` | `5e1fe25` |
| G415 | `5e2d8e9` | `b649519` | `a64bd95` |
| T354 | `fb2863c` | `ff28c13` | `d4ff11a` |
| G416 | `86829a0` | `e1da273` | `1668c5e` |
| T362 | `3aa670a` | `70e4bf2` | `70e4bf2` |
| G423 | `efc042d` | `abb562a` | `abb562a` |

In B131, `suiteio.py` converted the two counts of errors above threshold from NumPy integers into Python integers for the JSON report. T353 preserves the first attempt's tables and exception. Its three companion studies were originally scored after the reporting fix. This audit also ran those three untouched freezes and verified the two score tables against their released versions.

In B134, `run.py` converted the primary-pass and rival-rejection verdicts from NumPy booleans into Python booleans for the JSON report. T362 and G423 each preserve their first scoring tables in a scoped commit before this fix.

The original histories in each experiment ZIP contain the freeze, source diff and correction. Each independently replayed freeze produced the archived `forecast.csv`, `paths.csv` and `scores.csv`.
