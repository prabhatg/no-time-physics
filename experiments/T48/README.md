# Replay T48

From this directory run `bash replay.sh`. The script verifies frozen source hashes and recovers the original pre-score Git tree from lock_history.bundle. It runs the independent forecast and instrument in a temporary directory and checks the recorded probabilities or energy ledgers, the pass flags and the plotted figure. Python, NumPy, SciPy and Git are required. [Environment](environment.txt) · [Protocol](protocol.md) · [Results](result.md) · [Raw observations](observations.csv) · [Frozen forecasts](forecast.csv) · [Checks](checks.csv)

The algebra supplement uses Lean 4.19.0 and Z3 4.13.3. Run `lean formal/MatchedBin.lean` and `python3 formal/check.py` to verify the specific equality or bound in those files. These algebraic checks supplement the frozen observations. [Lean source](formal/MatchedBin.lean) · [Z3 query](formal/check.smt2)
