# Replay T19

[Protocol](T19_protocol.md) · [Experiment report](T19_result.md) · [Environment](environment.txt)

From this directory:

```sh
python replay.py
```

The replay runs calibration and exact prediction in a temporary directory, then scores the saved predictions with independent pulsed Hamiltonians. It compares all exact predictions and count-only bounds byte for byte and each numerical table to 1e−10 absolute/relative tolerance. To verify the rational record without scientific packages, use `python verify_exact.py`.

To run the two stages separately:

```sh
tmpdir=$(mktemp -d)
python run.py predict --out "$tmpdir"
python run.py score --lock "$tmpdir" --out "$tmpdir"
python verify_exact.py "$tmpdir"
```

[fixtures.json](fixtures.json) defines the simulated specimens, timed benchmark rates and held-out word bank. The ordered predictor obtains the signed coefficients by fitting [independent calibration records](calibration.csv). [predictions.csv](predictions.csv) gives exact amplitudes and readings; [predicted_density.csv](predicted_density.csv) gives all exact matrix entries. [lock.sha256](lock.sha256) fixes these records before timed evaluation. In the `word` column an empty field means no encounters. Letters are listed in encounter order.

[Timed readings](timed_readings.csv) give elapsed evaluator time in units of the inverse hopping frequency, exit mass, and raw terminal signals. [Timed matrices](timed_density.csv) give both time schedules' raw terminal matrices plus position-traced matrices for the default schedule. [count_oracle.csv](count_oracle.csv) gives each coordinate range, extremizing words, midpoint and unavoidable worst error for any order-blind count reader. [Checks](checks.csv) · [Figure](T19.svg)
