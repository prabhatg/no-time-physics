# Replay G111

From this directory run `bash replay.sh`. The script verifies frozen source hashes and recovers the original pre-score Git tree from lock_history.bundle. It runs the independent forecast and instrument in a temporary directory and checks the recorded probabilities or energy ledgers, the pass flags and the plotted figure. Python, NumPy, SciPy and Git are required. [Environment](environment.txt) · [Protocol](protocol.md) · [Results](result.md) · [Raw observations](observations.csv) · [Frozen forecasts](forecast.csv) · [Checks](checks.csv)

The algebra supplement uses Lean 4.19.0 and Z3 4.13.3. Run `lean formal/LocalGauss.lean` and `python3 formal/check.py` to verify the specific equality or bound in those files. These algebraic checks supplement the frozen observations. [Lean source](formal/LocalGauss.lean) · [Z3 query](formal/check.smt2)

## Later driven measurement

A separately frozen [one-link spectroscopy supplement](spectroscopy/README.md) applied a finite external drive at the primary static gap. For pulse duration 256 ℏ/σ, the measured ground-line probability was **0.348745** at the predicted frequency, below **0.000154** at both nominal first-null side frequencies, and zero with a forbidden projected source flip. The supplement’s 110 checks run through the ordinary replay and are counted separately from the 193 primary checks. [Lab-frame observations](spectroscopy/observations.csv) · [Supplement protocol](spectroscopy/protocol.md)
