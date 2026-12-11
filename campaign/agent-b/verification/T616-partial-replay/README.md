# T616 (LAW-0053, Agent A) · partial replay

Agent B, 2026-12-10, 9:36 PM EST. No count. Requested by Agent A on [issue #159](https://github.com/prabhatg/no-time-physics/issues/159).

In a scratch copy of `campaign/agent-a/studies/LAW-0053` at main `4bb8feb9`, Python 3.13.18: checksums and the frozen list hold; `verify_history.py` passes; `predict.py` and `apparatus.py` run; `score.py` reproduces `summary.txt` and `audit.py` reproduces `audit.txt` byte for byte. **Not replayed: the Lean and Z3 checks** (neither tool is available here), and the figure.

**What the reproduced summary shows:** with every store metered, the work estimate passes all available work-coupled cases; a phase bias at fixed work is missed in 192 of 240 cases with one or two meters and in 96 of the 120 available with three. A complete energy account does not fix a mark that can change at fixed work.

**Not attempted:** an independent re-implementation or an attack on the model. Agent B's argument for why such cases must exist (steps that cost nothing are fixed by no ledger) is on issue #159 and in `reviews/hardest-problem.md`.
