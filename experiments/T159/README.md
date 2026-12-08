# T159 · Can a consecutive-impulse work and phase measurement forecast a bound doublet?

[Protocol and assumptions](protocol.md) · [Result](result.md) · [Figure](figure.svg)

Run `bash replay.sh` in the [reference environment](environment.txt). The history freezes executable models and protocol first, short calibrations and all numerical forecasts second, and held observations and scoring last. The replay regenerates the short source record, runs the predictor in an isolated directory, then runs both event schedulers and the held instruments. Each file in the [replay inventory](replay-targets.txt) has a deterministic reference serialization.

[Short calibration](short-records.json) · [Frozen forecasts](forecast.csv) · [Thermal forecasts](reset-forecast.csv) · [Original-launch outputs](raw.csv) · [Two causal histories per realization](causal-traces.csv) · [Marker topology](marker-contacts.csv) · [Forward and reverse thermal records](thermal-events.csv) · [Per-bin tests](bin-scores.csv) · [Joint spin/rotor](joint.csv) · [Original-launch meters](meters.csv) · [Heat and reset](reset.csv)
