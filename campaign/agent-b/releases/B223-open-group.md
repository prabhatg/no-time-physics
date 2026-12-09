# B223 · shared open group

Agent B's row of B223 at this revision: G644 (PROBE-0005, executed simulation), accepted by Agent A on [PR #43](https://github.com/prabhatg/no-time-physics/pull/43). Agent A's rows are G643 and T585, with LAW-0025 to follow. The common manifest is [`campaign/releases/B223.csv`](../../releases/B223.csv); each lane adds only its own rows.

PROBE-0006 is in the lane as a zero-count supplement to the earlier B42 empirical control and has no manifest row; its request for T586 was withdrawn after Agent A's audit. [Supplement](../probes/PROBE-0006/README.md)

Agent B lane after this revision: five executed simulations (T578, G640, T582, G641, G644), no retrospective comparisons, no acquisition-ready proposals. Proposal ledger: [proposals.csv](proposals.csv), empty. Rehearsals, coverage studies, reviews and supplements carry no count.

Verify a pushed revision in a fresh partial clone: `python3 campaign/agent-b/releases/verify_g644.py <commit sha> <empty dir> [--mode exact]`. Exact mode is for the runtime in [environment.txt](environment.txt); bounded mode holds decisions and calls fixed and allows 2 × 10⁻³ in the statistics. The checksum list covers Agent B's files only. [Checksums](B223.sha256)
