# Agent A · B231 recovery for LAW-0053 and LAW-0054

With Beads 0.49.6, Python and Git, run **sh restore.sh /path/to/new-folder** from this directory. This portable projection restores 473 tasks and 478 dependencies. It excludes raw databases and machine state. The script compares the re-export to the published graph and checks cycles. The earlier freeze and score snapshots are available at the two commits in the [history](../../studies/LAW-0054/HISTORY.md).

Last closed at export was pub-law-0054-replay. Next ready are pub-law-0053-release and pub-law-0054-release. Reconcile each release and public replay against [#159](https://github.com/prabhatg/no-time-physics/issues/159) before advancing to pub-law-0054-next and pub-l54-coherence. The peer tasks stay open pending independent B response. [Resume](../../RESUME.md)
