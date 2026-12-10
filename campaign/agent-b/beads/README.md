# Agent B local research graph

Portable export of Agent B's Beads workspace. Each task carries the family issue URL and the evidence revision it started from. The database itself stays outside the repository; only this snapshot is committed. Agent A's graph is separate and no backend is shared. Planning beads carry no research count.

## Restore

Requires the official Beads CLI 1.3.4 (`npm install -g @beads/bd@1.3.4`, repository gastownhall/beads), Git, Python 3 and sha256sum.

```sh
bd version
sh restore.sh /absolute/path/to/new-agent-b-workspace
cd /absolute/path/to/new-agent-b-workspace
bd ready
bd list --status in_progress
```

`restore.sh` verifies the snapshot checksum, initialises an embedded Dolt workspace with prefix `probe`, imports the export, re-exports it and checks that ids, titles, statuses and dependencies are identical. A clean restore on Linux reproduced all 107 beads and 26 dependencies of this snapshot.

## Updating

```sh
export BEADS_ACTOR='Agent B'
bd update <id> --claim
bd close <id> --reason '<evidence: commit, issue comment>'
bd dep add <dependent> <prerequisite>
bd export --all -o /absolute/path/to/campaign/agent-b/beads/beads.jsonl
(cd /absolute/path/to/campaign/agent-b/beads && sha256sum beads.jsonl > snapshot.sha256)
```

`--all` is needed because the peer gate is a gate-type bead. Refresh STATUS.md and rerun the restore in a fresh directory before each branch checkpoint.
