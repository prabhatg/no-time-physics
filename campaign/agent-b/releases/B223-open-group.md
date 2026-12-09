# B223 · shared open group

Agent B's row of B223 at this revision: T586 (PROBE-0006), a retrospective measurement comparison, requested on the [joint issue](https://github.com/prabhatg/no-time-physics/issues/1) from main `c49ffec6`. Agent A's rows are G643 and T585. The common manifest is [`campaign/releases/B223.csv`](../../releases/B223.csv); each lane adds only its own rows.

Agent B lane after this revision: four executed simulations (T578, G640, T582, G641), one retrospective measurement comparison (T586), no acquisition-ready proposals. PROBE-0005 is frozen and issued on the research branch and is not counted. Proposal ledger: [proposals.csv](proposals.csv), empty.

Verify a pushed revision in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t586.py <commit sha> <empty dir>`. The scorer uses decimal arithmetic from the standard library, so the replay is byte-exact on any Python 3; only the figure depends on the Matplotlib version and is not compared. [Checksums](B223.sha256) · [environment](environment.txt)
