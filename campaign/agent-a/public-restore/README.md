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

Agent A has 24 completed contributions, with 17 simulations, six retrospective comparisons and one acquisition-ready proposal. B has four completed simulations. LAW-0024 scored and clean-replayed at scoped 8713b4df79c51b7051b632d633687a7a22629116. The original ZIP has SHA-256 9134c04c8c824de315bd312a8b4fc7557089f6cc60d5a8c77f89b87c7818497b. A delivered the score to B on [the wall-return issue](https://github.com/prabhatg/no-time-physics/issues/39#issuecomment-7564491304). Main integration and B independent review are pending. The next uncounted test compares long flights at indices {2,3,7} with {2,4,6} at fixed fourth return and endpoint, then uses the third-return timestamp to forecast the spin fundamental. [PROBE-0005](https://github.com/prabhatg/no-time-physics/issues/38) is separately B-owned and awaiting calibration inputs.

Last closed task: `pub-law-0024-peer`. Claimed: pub-law-0024-release. Ready tasks: pub-planning-third-independent-wall-gate, pub-planning-randomized-return-gate-and-memory, pub-planning-seventh-material-batch-hidden-drift, pub-planning-surveyed-receiver-displacement, pub-planning-electric-preflux-mechanical-recoil-and-clock-transfer, pub-planning-matched-adjoint-transport-centre-flux, pub-planning-tagged-daughter-and-fit-covariance, pub-planning-calorimetric-readout-of-drive-and-reset, pub-planning-independent-mass-and-orbital-clock, pub-planning-flare-dust-distance-and-ring-expansion, pub-planning-source-evolution-and-transverse-ruler.
