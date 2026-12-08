# G212 · Two-stroke finite calorimetry, blocked exchanges and material–battery information

[Registered protocol](protocol.md) · [Held result and limitations](result.md). Run `bash replay.sh` with the [reference environment](environment.txt) to regenerate every [listed output](replay-targets.txt).

| Record | Content |
|---|---|
| [Short calibration](calibration.json) | Only short observations used in the prediction stage |
| [Numeric forecasts](predictions.csv) | Both complex quadratures for every held prediction |
| [Raw instrument outputs](raw.csv) | Statewise readouts or event-bin records |
| [Reduced observations](observations.csv) | Independent device output by case and world |
| [All scores](scores.csv) | Error and eligibility decisions, including failed forecasts |
| [Model totals](summary.csv) | Maximum error and pass counts |
| [Figure](figure.svg) | Comparisons within tolerance |
