# Replay T20

From this directory run:

```sh
bash replay.sh
```

The replay verifies the frozen protocol and input hashes, recreates the four calibration measurements and all exact predictions in a temporary directory, checks the lock byte for byte, scores the independent full circuit, and compares all reference table values. It also regenerates the SVG. The report identifies the principal thresholds and any misses. [Experiment protocol](T20_protocol.md) · [Result](T20_result.md) · [Formal supplement](formal/README.md)

Manual entry points are `python predict.py --out DIR` to recreate the calibration and lock, and `python run.py --lock DIR --out OTHERDIR` to score that lock. The reference readings.csv includes both raw and conditional B and each predictor. density.csv contains all unnormalized complex 3×3 material matrix entries by case, phase setting, port and marker. checks.csv contains all frozen comparisons and diagnostics. Read-marker masses use all original launches as the denominator. Conditional readings are empty on an exactly dark port.

With Lean 4.19.0 on PATH and Z3 4.13.3 installed, `bash replay.sh --formal` also runs the exact witness and the phase-blind prediction bounds.
