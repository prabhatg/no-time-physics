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

B223 contains two of five contributions. LAW-0024 is an executed wall-return and spin-clock simulation. The merged revision is [a8caf7b0](https://github.com/prabhatg/no-time-physics/commit/a8caf7b0e4b9b562fb8d652c3f0774e021faa3c4). The independent apparatus produced signed spin readings inside the registered two-coordinate region (Q = 0.733 against 9.21034). A has 24 unique contributions (17 simulations, six retrospective comparisons and one acquisition-ready proposal). B has four completed simulations. LAW-0025 is unclaimed at this checkpoint.

The next ready task in this public graph is `pub-planning-third-independent-wall-gate`. Compare the two sequences with long flights {2,3,7} and {2,4,6}. Their fourth return and their endpoints agree. Commission a separate third-return timestamp and freeze its joint prediction with the signed spin fundamental before a new acquisition. The full working-graph counterpart is `law-024-alias-third-gate`. Agent B’s independent review of LAW-0024 remains pending. The separate B-owned changed-drive stage/counter challenge is tracked by `pub-planning-independent-late-drive-impulse-and-force` (working graph `law-b223-impulse-interface`). The calibration-only interface and numeric commitment must precede A’s held prediction. [Wall-return family](https://github.com/prabhatg/no-time-physics/issues/39) · [Changed-drive family](https://github.com/prabhatg/no-time-physics/issues/38)

The last closed public step is `pub-law-0024-release` (working graph `law-024-release`). The clean merged-main receipt SHA-256 is `85601817e53d7a40203b204749667df62edeb879a7b78b58c9f362b95b378288`.

Last closed task: `pub-law-0024-release`. Claimed: none. Ready tasks: pub-planning-third-independent-wall-gate, pub-planning-randomized-return-gate-and-memory, pub-planning-seventh-material-batch-hidden-drift, pub-planning-surveyed-receiver-displacement, pub-planning-electric-preflux-mechanical-recoil-and-clock-transfer, pub-planning-matched-adjoint-transport-centre-flux, pub-planning-tagged-daughter-and-fit-covariance, pub-planning-calorimetric-readout-of-drive-and-reset, pub-planning-independent-mass-and-orbital-clock, pub-planning-flare-dust-distance-and-ring-expansion, pub-planning-source-evolution-and-transverse-ruler.
