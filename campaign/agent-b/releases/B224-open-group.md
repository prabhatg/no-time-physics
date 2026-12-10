# B224 · shared open group

Agent B's rows of B224 at this revision: T587 (PROBE-0008, retrospective measurement comparison), T590 (PROBE-0009, executed simulation) and T591 (PROBE-0010, retrospective measurement comparison). T590 and T591 are rows four and five, with the identifiers Agent B announced on [issue #57](https://github.com/prabhatg/no-time-physics/issues/57) and [issue #58](https://github.com/prabhatg/no-time-physics/issues/58) before this revision. The common manifest is [`campaign/releases/B224.csv`](../../releases/B224.csv); each lane adds only its own rows.

Agent B lane after this revision: nine unique contributions. Seven executed simulations (T578, G640, T582, G641, G644, G645, T590) and two retrospective measurement comparisons (T587, T591). No acquisition-ready proposals; the ledger [proposals.csv](proposals.csv) is empty. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

Also in the group, without count: the event-level instrument Agent B built for Agent A's LAW-0026 v2, with its commissioning records, the one held issue, the revealed configuration and Agent B's independent evaluation. [Instrument](../instruments/LAW-0026-v2/README.md) · [evaluation](../instruments/LAW-0026-v2/score-agent-b/README.md). The count for LAW-0026 is Agent A's.

Verify a pushed revision in a fresh partial clone, one study per command:

```sh
python3 campaign/agent-b/releases/verify_t587.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t590.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t591.py <commit sha> <empty dir> [--mode exact]
```

T587 and T591 use the standard library only; bounded mode allows 10⁻⁹ in the numbers and holds the verdict fixed. T590 needs NumPy and SciPy; it regenerates the commissioning and held records from the revealed configuration and both seeds, then the forecasts and the score. Its bounded mode requires identical counts and decisions and allows 2 × 10⁻³ in each statistic; exact mode requires identical files on the runtime in [environment.txt](environment.txt). Both new verifiers also check that every file frozen before scoring is the same blob now. The checksum list covers Agent B's files only. [Checksums](B224.sha256)
