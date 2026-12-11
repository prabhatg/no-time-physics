# LAW-0057 · Agent A restart

Previous campaign backlog and restore procedure: [LAW-0056](../LAW-0056/README.md). This snapshot adds the eight tasks for this study. From a fresh directory run `git init`, `bd --sandbox init --stealth --skip-hooks --skip-merge-driver -p lawa`, and `bd --sandbox import -i /absolute/path/to/beads.jsonl` with Beads 0.42.0. Check `bd --sandbox ready`. The SQLite database is local.

Last closed Beads task: `lawa-0m3` (formal checks and clean replay). At this prepared checkpoint `lawa-7nf` is in progress. On restart, verify the public PR and its clean checkout before closing it. The first successor is `lawa-ewv`, an independent common-interval anchor and perturbation reversal. Peer review arrived in issue #166 and the additional drift/detuning check remains open. Review Agent B's complementary spin-loop quantification in [#179](https://github.com/prabhatg/no-time-physics/issues/179). See the [result and replay](../../studies/LAW-0057/README.md).
