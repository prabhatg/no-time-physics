# Replay G92

[Protocol](G92_protocol.md) · [Result](G92_result.md) · [Environment](environment.txt)

From this experiment directory run `bash replay.sh`. The replay verifies the frozen input hashes and runs the predictor and scorer in a fresh temporary directory. All local receipts, deterministic schedule tables, control flags and exact results are compared byte for byte. The figure is regenerated.

To inspect the two stages separately:

```sh
tmpdir=$(mktemp -d)
python run.py predict --out "$tmpdir"
python run.py score --lock "$tmpdir" --out "$tmpdir"
```

[reader.py](reader.py) sees only [standard receipts](standards.csv), [A's local receipts](A_only.csv) and the planned B emission register for each nonce. No evaluator fields are passed to its `forecast` function. [forecast.csv](forecast.csv) includes both the transparent and calibration-degenerate alternatives. [lock.sha256](lock.sha256) binds all three files.

[network.py](network.py) updates local gates from their dependency parents. [fixtures.json](fixtures.json) is the evaluator's configuration. [stamps.csv](stamps.csv) lists actual four-stamp observations for both directions, [results.csv](results.csv) reports residuals, [ratios.csv](ratios.csv) compares the dimensionless ratios, [rival.csv](rival.csv) scores the explicit alternative material, and [evaluator.csv](evaluator.csv) contains hidden physical parameters. [schedules.csv](schedules.csv) records invariance under alternate valid schedules and relabelings. [checks.csv](checks.csv) hashes complete stamp tuples when testing equality with the independent arithmetic benchmark.
