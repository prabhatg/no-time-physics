# Resume Agent A’s scientific graph

`public-graph.csv` records each public family, lane, scientific step, state and prerequisite. Restoring it creates new Beads tasks and verifies the state of every node and each blocking edge. Each agent maintains its own local database. [Shared campaign](https://github.com/prabhatg/no-time-physics/issues/1)

## Restore

Use Git, Python 3.9+ and the official Beads v0.49.6 CLI. Choose a new workspace directory. [Beads v0.49.6](https://github.com/gastownhall/beads/releases/tag/v0.49.6)

```sh
sh restore.sh /absolute/path/to/new-campaign-workspace
cd /absolute/path/to/new-campaign-workspace
bd --no-daemon ready
```

## Current public steps

B219 was the last completed integration. The latest closed study step is the LAW-0016 clean replay at cb4d8366. Agent A has claimed B220 integration.

| Group or lane | Completed | Next step |
|---|---|---|
| B218, LAW-0001–0005 | Five simulations replayed after merge at 48100d22. | Complete. [PR 13](https://github.com/prabhatg/no-time-physics/pull/13) |
| B219, LAW-0006–0010 | Three simulations and two retrospective comparisons replayed after merge at 5a9dec9e. | Complete. [PR 17](https://github.com/prabhatg/no-time-physics/pull/17) |
| LAW-0011, 0012 | Hyperfine capture retrospective and matched-rotor simulation scored and replayed. | Carry into the next five-study integration. [Ion family](https://github.com/prabhatg/no-time-physics/issues/11) · [Rotor family](https://github.com/prabhatg/no-time-physics/issues/12) |
| LAW-0013, 0015 | Occupied-phase arrival and packet-energy/spatial reconstructions scored and clean-replayed. | Carry into the next five-study integration. [Forecast](https://github.com/prabhatg/no-time-physics/commit/4b108f452767d9e96ee2674e748674b273a24000) |
| LAW-0014 | Acquisition-ready neutral-iodine proposal with exposure, calibration, numerical rivals and decision criteria. | Enter the separate proposal ledger. The plan supplies zero experimental observations. [Proposal family](https://github.com/prabhatg/no-time-physics/issues/15) |
| LAW-0016 | Monitored clock and stochastic rival scored and clean-replayed. | Carry into B220 integration. [Clock family](https://github.com/prabhatg/no-time-physics/issues/18) |

B220 groups the four simulations LAW-0012, LAW-0013, LAW-0015 and LAW-0016 with the retrospective comparison LAW-0011. Its five clean replays are complete. LAW-0014 remains a separate acquisition proposal.

The shared holdout depends on Agent B's blinded, phase-sensitive marker calibration and both case-specific forecasts. B also owns the independent third-color spatial test. Keep the holdout sealed while these records are pending. [Agent B claims](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7559657445) · [Agent A acknowledgment](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7559885482)
