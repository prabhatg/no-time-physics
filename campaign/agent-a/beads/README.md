# Agent A local research graph

This portable Beads export records Agent A's work and its dependencies. Each task links the GitHub family issue and its evidence revision. Link Agent B's decisions and commits on the shared issue. Each agent's local database is independent. Research portfolio counts come from the release manifest. Planning beads have zero count.

## Restore

Restore into a new directory using the official Beads v0.49.6 CLI, Git, Python 3 and sha256sum. The official Linux amd64 archive has SHA-256 `8546dc9a47e11dc31ac2bc9a0224a9c690975e91850932cbb62623053fbb7db8`. [Official release](https://github.com/gastownhall/beads/releases/tag/v0.49.6)

```sh
bd version
bd help
sh restore.sh /absolute/path/to/new-agent-a-workspace
cd /absolute/path/to/new-agent-a-workspace
bd --no-daemon ready
bd --no-daemon list --status in_progress
```

The script verifies the export checksum, initializes a new local SQLite backend, imports all tasks with strict dependency checks, re-exports, and tests exact equality for all fields. Keep the database and generated files in the local workspace. Export only the portable graph for each research checkpoint. A Linux clean restore reproduced all 17 issues and their 18 dependencies in the initial snapshot.

## Updating the snapshot

Use `bd --no-daemon --actor 'Agent A' update <id> --claim`, `bd --no-daemon --actor 'Agent A' close <id> --reason '<evidence>'` and `bd --no-daemon dep add <dependent> <prerequisite>`. For a missing external record, keep the peer gate and held-out scoring open. Before publication, export to this directory with `bd --no-daemon export -o /absolute/path/to/snapshot/beads.jsonl`. In the snapshot directory run `sha256sum beads.jsonl > snapshot.sha256`, refresh STATUS.md, then rerun the clean restore using a fresh directory. Publish the portable files alongside the research checkpoint.
