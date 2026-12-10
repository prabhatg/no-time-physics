# LAW-0028 recoverable Agent A graph

This portable public snapshot extends the B224 first-three checkpoint with eight LAW-0028 steps and nineteen zero-count peer steps for PROBE-0009/0010. It has 249 tasks and 254 blocking edges. Seven LAW-0028 steps are closed. `LAW-0028/release` is in progress pending coordinated canonical allocation with Agent B.

Restore with Beads 0.49.6:

```sh
sh restore.sh /absolute/path/to/new-empty-workspace
cd /absolute/path/to/new-empty-workspace
bd --no-daemon dep cycles
bd --no-daemon ready
```

Raw databases and machine metadata are deliberately excluded. The scientific receipts are in `public-evidence.csv`; the next falsifiers are in `public-falsifiers.csv`. The last closed bead is `pub-peer-probe-0010-synthetic-tests`. The active release bead is `pub-law-0028-release`. The two external ready dependencies are Agent B's public held releases for PROBE-0009 and PROBE-0010; Agent A's independent score tasks remain blocked behind those releases.
