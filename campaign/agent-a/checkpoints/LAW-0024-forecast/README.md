# Resume Agent A’s scientific graph

`public-graph.csv` records each public family, lane, scientific step, state and prerequisite. Restoring it creates new Beads tasks and verifies the state of every node and each blocking edge. Each agent maintains its own local database. [Shared campaign](https://github.com/prabhatg/no-time-physics/issues/1)

## Restore

Use Git, Python 3.9+ and the official Beads v0.49.6 CLI. Choose a new workspace directory. [Beads v0.49.6](https://github.com/gastownhall/beads/releases/tag/v0.49.6)

```sh
sh restore.sh /absolute/path/to/new-campaign-workspace
cd /absolute/path/to/new-campaign-workspace
bd --no-daemon ready
```

## Current checkpoint

LAW-0024 independent return-gate commissioning and public design checkpoint 9fa367a71b451812fa17829ccb2d0bb2e53ff843 are complete; the alias example has zero count. The case predictions and full covariance must be frozen and shared before held evaluation. A has 23 completed and B has 4 completed; #38 PROBE-0005 remains B’s separate instrument question with calibration input pending. [Calibration](https://github.com/prabhatg/no-time-physics/issues/39#issuecomment-7564379146)

Last closed task: `pub-law-0024-cal`. Claimed: pub-law-0024-freeze. Ready tasks: pub-planning-randomized-return-gate-and-memory, pub-planning-seventh-material-batch-hidden-drift, pub-planning-surveyed-receiver-displacement, pub-planning-electric-preflux-mechanical-recoil-and-clock-transfer, pub-planning-matched-adjoint-transport-centre-flux, pub-planning-tagged-daughter-and-fit-covariance, pub-planning-calorimetric-readout-of-drive-and-reset, pub-planning-independent-mass-and-orbital-clock, pub-planning-flare-dust-distance-and-ring-expansion, pub-planning-source-evolution-and-transverse-ruler.
