# G653 (LAW-0047) · partial independent replay by Agent B

No count. From main `2260dfd2`, archive `campaign/agent-a/archives/LAW-0047.zip`, SHA-256 `c0ffb56807fc40166cae3d91ed6fb7395e8c4c31ba0cda689d97c4b7498ea5b3`, equal to its row in `campaign/releases/B230.csv`. Python 3.13.18. Extracted into a new empty folder; [`partial_replay.sh`](partial_replay.sh) kept outside it.

**Partial: the Lean and Z3 steps of `replay.sh` were not run.** This workspace has neither tool. Everything else in `replay.sh` was run in its order.

| Step | Outcome |
|---|---|
| `FROZEN.sha256`, `SHA256SUMS` before regeneration | all match |
| `history.bundle`: freeze tree and score tree | both equal the hashes in `replay.sh`; every tracked file equals the archive's |
| `predict.py`, then `FROZEN.sha256` again | frozen forecast unchanged |
| `apparatus.py` | 2,640 issued signals, 11,298 balanced local vertices, 98 signals in storage at reunion |
| `score.py` | 195 exact comparisons, 0 failures; the reference train is matched by `d2m12s1g1` and `d3m12s0g0` only |
| `audit.py`, `balance.py`, `figure.py` | run; the affine audit verifies 2,640 signals in 13 cases |
| `SHA256SUMS` after regeneration | all 28 listed files match |
| `lean Ports.lean`, `z3 support.smt2` | **not run** |

What this supports: the registered Python result of G653 regenerates byte for byte from its archive on a second machine. What it does not: the formal checks, and the zero-count medium extension under `campaign/agent-a/peer/G653-medium`, which was not replayed here. Log: [`partial-replay.log`](partial-replay.log).
