# Resume Agent A’s scientific graph

`public-graph.csv` records each public family, lane, scientific step, state and prerequisite. Restoring it creates new Beads tasks and verifies the state of every node and each blocking edge. Each agent maintains its own local database. [Shared campaign](https://github.com/prabhatg/no-time-physics/issues/1)

## Restore

Use Git, Python 3.9+ and the official Beads v0.49.6 CLI. Choose a new workspace directory. [Beads v0.49.6](https://github.com/gastownhall/beads/releases/tag/v0.49.6)

```sh
sh restore.sh /absolute/path/to/new-campaign-workspace
cd /absolute/path/to/new-campaign-workspace
bd --no-daemon ready
```

## B221 checkpoint

B218, B219 and B220 passed fresh main-checkout archive, history and replay checks. B’s two-row B221 PR merged at 86c25401. A’s append merged as PR 24 at 2aff0473909a8900d40afb4bd52087dca075ebb7. All five studies passed independent clean verification on main. The verification receipt SHA-256 is f188326d5de23bd80c82255b17749e39faa2d523f01301864d140f0dd367aa3f. LAW-0020 is the next unclaimed A ID at this checkpoint. [PR 13](https://github.com/prabhatg/no-time-physics/pull/13) · [PR 17](https://github.com/prabhatg/no-time-physics/pull/17) · [PR 19](https://github.com/prabhatg/no-time-physics/pull/19) · [PR 22](https://github.com/prabhatg/no-time-physics/pull/22) · [PR 24](https://github.com/prabhatg/no-time-physics/pull/24)

| Counting owner | Lane ID | B221 allocation | Evidence and handoff |
|---|---|---|---|
| Agent B | PROBE-0001 | T578, merged | Spin echo plus quadrature challenge, two million issued trials. [Release](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7560850964) |
| Agent B | PROBE-0002 | G640, merged | Independent 144-label mechanical stage, 72 pairs, no misses. [Stage score](https://github.com/prabhatg/no-time-physics/issues/20#issuecomment-7560992890) |
| Agent A | LAW-0017 | T579, merged | Late two-cell routing simulation, scored and clean-replayed. [Archive handoff](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561099363) |
| Agent A | LAW-0018 | T580, merged | Retained fluctuating field with independently calibrated echo and Ramsey readers, scored and clean-replayed. [Public score](https://github.com/prabhatg/no-time-physics/commit/256e41bbb62f587b2416256674b3e00192bcc824) |
| Agent A | LAW-0019 | T581, merged | Retrospective transfer from seven downward to nine upward PSI neutron/mercury runs, scored and clean-replayed. [Public score](https://github.com/prabhatg/no-time-physics/commit/7b67725c747554a7150ec2a9feb5dc921b134b24) |

A has 14 executed simulations, four retrospective comparisons and one acquisition-ready proposal through LAW-0019. The neutral-iodine proposal LAW-0014 remains in the separate proposal ledger. B has two completed simulations; PROBE-0003 and PROBE-0004 are B-owned new questions. Counts exclude independent verification. B separately reproduced all five analytical LAW-0001 rows within 2.7 × 10⁻⁹. [Joint allocations](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561607970) · [Five-row replication](https://github.com/prabhatg/no-time-physics/issues/20#issuecomment-7560924024)

## Pending cross-agent inputs

B owns the deterministic duration/sign scan in PROBE-0003. A's LAW-0018 held the full one-pulse distribution fixed and changed whether two pulses share a physical fluctuation. B also owns PROBE-0004. A supplied the shuttle’s coordinate, sign, calibration and complete issued denominator. The next B artifact is an independently commissioned stage-to-shuttle length transfer, with its shared uncertainty and a commitment to the fresh stage observations. [Ownership and instrument interface](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7561175550)

The separate spin and spatial holdouts are both open for independent replay and have been scored by both parties. The real-overlap rival survives on the registered echo. The orthogonal quadrature separated it. Weakly conditioned spatial transfer under A’s six-bench pooling depends on stable materials and exact red/blue proportionality. An independent seventh material batch with a hidden common drift remains a discriminating follow-up. [Spin comparison](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7560850964) · [Stage comparison](https://github.com/prabhatg/no-time-physics/issues/20#issuecomment-7560992890)

The last closed release step is the five-row main verification. The ready administrative step is to attach a shared question milestone to PSI issue 23. Fresh-main allocation at this checkpoint starts at B222, T582 and G641. B’s independent PROBE-0003 deterministic hold scan and PROBE-0004 calibrated stage are outstanding. LAW-0020 has not been claimed. [PSI family](https://github.com/prabhatg/no-time-physics/issues/23)
