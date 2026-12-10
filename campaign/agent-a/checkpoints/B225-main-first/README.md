# LAW-0028 recoverable Agent A graph

This portable public snapshot extends the B224 first-three checkpoint with eight LAW-0028 steps, nineteen zero-count peer steps for PROBE-0009/0010 and two result-driven planning tasks. It has 251 tasks and 256 blocking edges. LAW-0028 is closed and main-merged as T592, first row of B225. Agent B's T590/T591 holds and Agent A's independent scores are also closed.

Restore with Beads 0.49.6:

```sh
sh restore.sh /absolute/path/to/new-empty-workspace
cd /absolute/path/to/new-empty-workspace
bd --no-daemon dep cycles
bd --no-daemon ready
```

Raw databases and machine metadata are deliberately excluded. The scientific receipts are in `public-evidence.csv`; the next falsifiers are in `public-falsifiers.csv`. The last closed bead is `pub-law-0028-release`. The two new ready beads are `pub-planning-pair-cohort-terminal-spin` and `pub-planning-third-confinement-clock-harmonics`. Optional Agent B review of T592 remains external and non-blocking.
