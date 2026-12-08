# Replay G105

Run `bash replay.sh` to check all frozen files and repeat the independent field solves, paired readings, branch-train stamps and scores in a temporary directory. The copied T32 ledger, G95 calibration and G96 reference measurements are part of the experiment. [Results](result.md) · [Protocol](protocol.md) · [Joint readings](observations.csv) · [4096-cycle counters](branch_stamps.csv)

The supplementary algebra check uses Lean 4.19.0 and Z3 4.13.3. Run `lean formal/JointStamps.lean` and `python3 formal/check.py`. It checks the equality or bound in the named source file. These checks supplement the original predictions.
