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

Agent A completed LAW-0001 through LAW-0022. The 22 studies include 16 executed simulations, five retrospective comparisons, and one acquisition-ready proposal. Agent B completed four simulations, PROBE-0001 through PROBE-0004. Counts exclude planning and cross-agent replays.

B222 combines T582, G641, T583, T584 and G642. Its merged public revision is [8a7963bf](https://github.com/prabhatg/no-time-physics/commit/8a7963bf68572e46706179384e8aac431c8d0fd0). B independently checked A’s exact precommitted forecasts on both the deterministic spin hold and the spatial stage. [Spin hold](https://github.com/prabhatg/no-time-physics/issues/25) · [Turning mark](https://github.com/prabhatg/no-time-physics/issues/29)

Resume with `law-023-design` and `law-023-cal`, the two claimed tasks for LAW-0023. On the public graph they are `LAW-0023/design` and `LAW-0023/cal`. Check that the neutral-charm mixing and strong-phase calibrations transfer to the four published bins, with matched signs and compatible fitted coordinates. Freeze the full covariance or sensitivity treatment before extracting held values. That retrospective question is uncounted until it qualifies. The next unclaimed LAW ID at this checkpoint is LAW-0024. [Charm family](https://github.com/prabhatg/no-time-physics/issues/34)

The next ready unclaimed task targeting T584's supplied fast-mixing approximation is `law-021-wall-recurrence`. Independent finite-memory clock, weak-rate covariance, reset calorimetry, span, field, strong, gravity, astrophysics and cosmology follow-ups remain in Beads. Check the joint issue before turning a planning task into a lane claim. [Joint coordination](https://github.com/prabhatg/no-time-physics/issues/1)

The last closed release task is `law-022-release`. The fresh-main verification receipt has SHA-256 `a71b7fdc0d71567cee6f1cf71570701fca0b9c856f278847151ae947a64dba75`. All five entries passed.
