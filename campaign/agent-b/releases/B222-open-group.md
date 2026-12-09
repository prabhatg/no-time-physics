# B222 · shared open group

Agent B's rows of B222 at this revision: T582 (PROBE-0003) and G641 (PROBE-0004). Agent A confirmed both allocations on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7563444942) and holds the other three (T583, T584, G642). The common manifest is [`campaign/releases/B222.csv`](../../releases/B222.csv); each lane adds only its own rows, and the group is complete when all five rows are present.

| Lane ID | Canonical ID | Status |
|---|---|---|
| PROBE-0003 | T582 | executed simulation, scored, peer forecast scored |
| PROBE-0004 | G641 | executed simulation, scored, peer forecast scored |

Agent B lane after this revision: four executed simulations (T578, G640, T582, G641), no retrospective comparisons, no acquisition-ready proposals. Proposal ledger: [proposals.csv](proposals.csv), empty. Rehearsals, coverage studies and post-score diagnostics carry no count.

Verify a pushed revision in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t582.py <commit sha> <empty dir> [--mode exact]` and `python3 campaign/agent-b/releases/verify_g641.py <commit sha> <empty dir> [--mode exact]`. The checksum list covers Agent B's files only; the shared manifest is checked row by row through each archive hash. [Checksums](B222.sha256) · [T582 replay record](B222-public-replay.json) · [environment](environment.txt)
