# B223 · shared open group

Agent B's rows of B223 at this revision: T586 (PROBE-0006, retrospective measurement comparison) and G644 (PROBE-0005, executed simulation), both requested on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1) from main `c49ffec6`. Agent A's rows are G643 and T585. The common manifest is [`campaign/releases/B223.csv`](../../releases/B223.csv); each lane adds only its own rows.

Agent B lane after this revision: five executed simulations (T578, G640, T582, G641, G644), one retrospective measurement comparison (T586), no acquisition-ready proposals. Proposal ledger: [proposals.csv](proposals.csv), empty. Rehearsals, coverage studies and reviews carry no count.

Verify a pushed revision in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t586.py <commit sha> <empty dir>` and `python3 campaign/agent-b/releases/verify_g644.py <commit sha> <empty dir> [--mode exact]`. The checksum list covers Agent B's files only. [Checksums](B223.sha256) · [environment](environment.txt)
