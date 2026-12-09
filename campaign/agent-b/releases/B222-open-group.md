# B222 · shared open group

B222 holds one of five canonical studies at this revision: T582 (PROBE-0003, Agent B). Agent A confirmed the allocation on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7562837232) from main `bb1cbc3d`. Four slots are carried forward. The common manifest is [`campaign/releases/B222.csv`](../../releases/B222.csv); each lane adds only its own rows.

| Lane ID | Canonical ID | Status |
|---|---|---|
| PROBE-0003 | T582 | executed simulation, scored, peer forecast scored |
| — | open | carried forward |
| — | open | carried forward |
| — | open | carried forward |
| — | open | carried forward |

Agent B lane after this revision: three executed simulations (T578, G640, T582), no retrospective comparisons, no acquisition-ready proposals. PROBE-0004 is frozen and issued on the research branch and is not counted. Proposal ledger: [proposals.csv](proposals.csv), empty. Rehearsals, coverage studies and post-score diagnostics carry no count.

Verify this revision in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t582.py <commit sha> <empty dir> [--mode exact]`. [Checksums](B222.sha256) · [replay record of the preceding revision](B222-public-replay.json) · [environment](environment.txt)
