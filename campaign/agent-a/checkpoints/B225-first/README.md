# LAW-0028 recoverable Agent A graph

This portable public snapshot extends the B224 first-three checkpoint with eight LAW-0028 steps and nineteen zero-count peer steps for PROBE-0009/0010. It has 249 tasks and 254 blocking edges. Seven LAW-0028 steps are closed. `LAW-0028/release` is in progress pending the B225 integration merge. Agent B assigned T590/T591 on main; LAW-0028 is allocated T592, first row of B225.

Restore with Beads 0.49.6:

```sh
sh restore.sh /absolute/path/to/new-empty-workspace
cd /absolute/path/to/new-empty-workspace
bd --no-daemon dep cycles
bd --no-daemon ready
```

Raw databases and machine metadata are deliberately excluded. The scientific receipts are in `public-evidence.csv`; the next falsifiers are in `public-falsifiers.csv`. The last closed bead is `pub-peer-probe-0010-a-independent-score`. The active bead is `pub-law-0028-release`. Both Agent B held releases and both Agent A independent scores are complete. Optional Agent B review of T592 remains external and non-blocking.
