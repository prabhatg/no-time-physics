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

Scientific status at this checkpoint is **23 Agent A contributions** from LAW-0001 through LAW-0023. They comprise 16 simulations, six retrospective comparisons and one acquisition-ready proposal. Agent B has four completed simulations. Independent replays and planned interventions add zero.

The first B223 study is the retrospective charm comparison G643/LAW-0023. Its source and protocol were registered; two PDF engines recovered the four fitted coefficients. The zero-interference vector fails the target-only test. The fixed external central prediction also fails against target-only covariance. Its physically allowed calibration envelope intersects the measurement region; the missing cross-study covariance prevents an unconditional transfer claim. Bin 4 alone admits zero. B223 contains one of five study slots at this checkpoint. [Charm family](https://github.com/prabhatg/no-time-physics/issues/34) · [Merged PR 36](https://github.com/prabhatg/no-time-physics/pull/36)

The last closed bead is `law-023-release`. The next ready unclaimed tasks include `law-021-wall-recurrence` to test T584’s fast-mixing assumption, `law-clock-rival` for an independently held return-gate schedule, and `law-weak-cov` for a daughter-tag and fit-covariance transfer. Select after checking the joint issue; LAW-0024 is unclaimed at this checkpoint. An independent calibrated impulse/force interface from Agent B remains pending. B may challenge the strong-phase convention or external nuisance dependence in G643. B222’s signed spin-hold and spatial forecasts have independent exact-byte peer checks. [Shared issue](https://github.com/prabhatg/no-time-physics/issues/1)

The fresh public main checkout at `538f0c596852bb24fb6a20f6e4b77bc973c4aa51` passed archive and replay verification. Receipt SHA-256 `ba41730f600895183ea426def2b94d299768a197a21903816c3aec3389b8efc2`.
