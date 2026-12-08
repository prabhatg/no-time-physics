# G197 · Can a return clock recover the separation measured by material bonds?

[Registered design and physical assumptions](protocol.md) · [Result](result.md) · [Figure](figure.svg)

The scoped Git history freezes the apparatus and executable sources first, the calibrated quantitative predictions second, and the held-out measurements and scores third. All five B43 archives share one apparatus. Each directory replays independently using its own identifier.

Run `bash replay.sh` with the versions in [environment.txt](environment.txt). It recreates the short observations, executes the predictor in an isolated directory containing only the public fixture definitions and short records, then generates the held instrument records and evaluates all registered models. Files in [replay-targets.txt](replay-targets.txt) are deterministic on the reference stack. The registered hardware and code are in [physical.py](physical.py), [shared.py](shared.py), [forecast.py](forecast.py) and [score.py](score.py).

[Short measurements](short-records.json) · [Fitted constants](fit.json) · [Frozen numerical forecasts](forecast.csv.gz) · [Raw weighted encounter records](contact-records.csv.gz) · [Raw instrument outputs](raw-outputs.csv) · [All route scores](scores.csv) · [Per-bin scores](bin-scores.csv.gz) · [Range comparisons](range.csv) · [Raw rod bonds](rod-bonds.csv) · [Wavefront contacts](rod-sweeps.csv)
