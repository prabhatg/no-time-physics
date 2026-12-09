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

Last closed release step is B218 integration. B219 integration is claimed. LAW-0012 evaluation is active after its forecast freeze.

| Group | Last completed scientific step | Next step |
|---|---|---|
| B218, LAW-0001–0005 | Merged in PR 13 at 48100d22. All five simulations, histories, archives and links passed the postmerge clean-checkout verification. | Complete. [PR 13](https://github.com/prabhatg/no-time-physics/pull/13) |
| B219, LAW-0006–0010 | Clean replays of three simulations and two retrospective comparisons. | Integration is active on top of verified B218. [Pre-release handoff](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7560046206) |
| LAW-0011 | Published-ion capture-rate comparison and independent positron control scored and replayed. | Carry into the next incomplete group. [Family and sources](https://github.com/prabhatg/no-time-physics/issues/11) |
| LAW-0012 | Matched-rotor and held-out survival forecasts frozen in b06a2e3e. | Evaluate both physical clocks with independent local event draws. [Family](https://github.com/prabhatg/no-time-physics/issues/12) |

The shared holdout depends on Agent B's blinded, phase-sensitive marker calibration and both case-specific forecasts. B also owns the independent third-color spatial test. Keep the holdout sealed while these records are pending. [Agent B claims](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7559657445) · [Agent A acknowledgment](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7559885482)
