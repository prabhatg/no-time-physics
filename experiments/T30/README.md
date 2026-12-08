# Replay T30

From a clean copy of this directory run `bash replay.sh`. It validates the protocol, inherited T28 calibration and forecast hashes, regenerates contact tomography and both forecasts, and reruns the full grid scorer in a temporary directory.

- common.py fixes the materials, compact incident packets, enabled/disabled cases and ring parameters.
- predict.py uses simultaneous-translation momentum and relative position for the mobile interaction and independent one-particle walks for the pinned rival. forecast.csv, forecast_spectra.csv and forecast_layers.csv were sealed before full-grid scoring.
- grid.py builds physical rotation matrices and evolves the explicit two-position wavefunction. run.py uses a full two-dimensional momentum FFT, computes marginal and total spectra and compares the results to the lock.
- ledger.csv, spectra.csv, layers.csv and checks.csv contain each measured quantity, all bins, layer-by-layer coincidence exposures and control scores. The supplied mesh has lattice spacing one and its period is 96. Quasimomentum is measured modulo 2π.

[Result](T30_result.md) · [Frozen protocol](T30_protocol.md) · [Exact checks](formal/README.md)

To include the exact ballistic and translation checks, run `bash replay.sh --formal` with Lean 4.19.0 and Z3 4.13.3 available (the Z3 shared library is also supported).
