# Replay T41

Run `bash replay.sh` in this directory. It regenerates the frozen analytical predictions and all independent tensor-product measurement probabilities, then checks the 15 Bell-parameter reductions and local energy counts. [Protocol](protocol.md) · [Report](result.md) · [Raw joint measurements](observations.csv) · [Bell parameters](chsh.csv)

The supplementary algebra check uses Lean 4.19.0 and Z3 4.13.3. Run `lean formal/LocalBell.lean` and `python3 formal/check.py`. It checks the equality or bound in the named source file. These checks supplement the original predictions.
