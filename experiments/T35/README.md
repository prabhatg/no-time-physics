# Replay T35

Run `bash replay.sh`. It verifies [all frozen hashes](locks.json), recomputes [the forecasts](forecast.py) and [the spacetime circuit](run.py) in a fresh directory, compares all three result tables and the figure, and checks the frozen thresholds. Python and Matplotlib are needed. [Environment](environment.txt)

The experiment includes the exact G97 matter calibration, G98 pickup calibration, and five G98 local-solver field samples used in the transfer. n indexes B at n−1/2, E at n, and the subsequent flux at n+1/2. The [report](result.md) explains both snapshot and two-slice preparations. For optional exact gauge verification run `python formal/check.py` with Z3 available as an executable or native library and `lean formal/Transport.lean` with Lean 4.19.
