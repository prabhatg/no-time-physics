# Replay G103

Run `bash replay.sh` in this directory. The command checks the locked inputs, repeats the predictions, solves the independent electrical and pulse apparatus in a temporary output directory, and compares observations, scores and the figure. [Report](result.md) · [Protocol](protocol.md) · [Observations](observations.csv)

The supplementary algebra check uses Lean 4.19.0 and Z3 4.13.3. Run `lean formal/Electrical.lean` and `python3 formal/check.py`. It checks the equality or bound in the named source file. These checks supplement the original predictions.
