# Replay T28

Run `bash replay.sh` from this directory. It checks the frozen input hashes, reconstructs the bench and all forecast rows, runs the four delivery policies and the independent synchronous benchmark, compares each output table with the reference, and redraws the figure.

- calibrate.py supplies only the isolated tomography specimens. Calibration rows A and B in calibration.csv contain theta, cos, sin, theta_fit and a signed single-collision polarization.
- network.py defines the finite bank and graph wiring. predict.py explicitly enumerates all histories. forecast.csv retains classical probabilities and both complex rail amplitudes.
- events.py implements the asynchronous vertex. The separate matrix.py evolves by prescribed layer. run.py compares the candidates and records all detector outputs and scheduler traces.
- Coordinates in events.csv are annotations applied after execution. The executor receives opaque vertex identifiers without a depth field. Schedulers process zero boundary amplitudes just like other messages.

[Experiment report](T28_result.md) · [Frozen protocol](T28_protocol.md)
