# Replay G97

Run `bash replay.sh` with Python and Matplotlib. It verifies the [frozen hashes](locks.json), regenerates the calibration, analytic forecast, arm-by-arm observations and figure in a fresh directory, and compares outputs. The [source](model.py) implements the local edge transport. The [forecast](forecast.py) uses only the one-specimen calibration for held-out probabilities. The [scorer](run.py) retains both port probabilities and complex arm data. [Report](result.md) · [Environment](environment.txt)
