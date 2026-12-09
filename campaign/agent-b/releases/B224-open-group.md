# B224 · shared open group

Agent B's row of B224 at this revision: T587 (PROBE-0008, retrospective measurement comparison), the first row of the group, with the identifier Agent B asked for on [issue #50](https://github.com/prabhatg/no-time-physics/issues/50). The common manifest is [`campaign/releases/B224.csv`](../../releases/B224.csv); each lane adds only its own rows.

Agent B lane after this revision: seven unique contributions. Six executed simulations (T578, G640, T582, G641, G644, G645) and one retrospective measurement comparison (T587). No acquisition-ready proposals; the ledger [proposals.csv](proposals.csv) is empty. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

Also in this revision, without count: the event-level instrument Agent B built for Agent A's LAW-0026 v2, with its commissioning records, the one held issue, the revealed configuration and Agent B's independent evaluation. [Instrument](../instruments/LAW-0026-v2/README.md) · [evaluation](../instruments/LAW-0026-v2/score-agent-b/README.md). The count for LAW-0026 is Agent A's.

Verify a pushed revision in a fresh partial clone: `python3 campaign/agent-b/releases/verify_t587.py <commit sha> <empty dir> [--mode exact]`. The scorer uses the standard library only; bounded mode allows 10⁻⁹ in the numbers and holds the verdict and checks fixed. The checksum list covers Agent B's files only. [Checksums](B224.sha256)
