# Restore the public B223 Beads graph

This export contains the public scientific tasks and blocking dependencies at the verified B223 main checkpoint. The full private working graph and local database are kept separately.

Put the official Beads v0.49.6 `bd` binary on PATH. From this directory run `sh restore.sh /absolute/path/to/a/new-directory`. The script checks the export checksum, imports into a new SQLite workspace, compares every exported field after import and lists ready tasks. Git, Python 3 and sha256sum are required.

Each new local task has the public prefix `pub-`. The CSV projection and its restore script describe the same public graph in scientific lane and stage names. See STATUS.md for portfolio totals, replay receipt and open work.
