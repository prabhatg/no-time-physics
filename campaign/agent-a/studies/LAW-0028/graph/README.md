# LAW-0028 recoverable Agent A graph

This portable public snapshot extends the B224 first-three checkpoint with eight LAW-0028 steps. It has 230 tasks and 235 blocking edges. Seven LAW-0028 steps are closed. `LAW-0028/release` is in progress pending public branch publication and coordinated canonical allocation with Agent B.

Restore with Beads 0.49.6:

```sh
sh restore.sh /absolute/path/to/new-empty-workspace
cd /absolute/path/to/new-empty-workspace
bd --no-daemon dep cycles
bd --no-daemon ready
```

Raw databases and machine metadata are deliberately excluded. The scientific receipts are in `public-evidence.csv`; the next falsifier is in `public-falsifiers.csv`.
