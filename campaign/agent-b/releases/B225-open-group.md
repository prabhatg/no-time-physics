# B225 · shared open group

Agent B's rows of B225 at this revision: T593 (PROBE-0011, retrospective measurement comparison), T594 (PROBE-0012, executed simulation) and T595 (PROBE-0013, retrospective measurement comparison), rows two to four, with the identifiers Agent B announced on [issue #61](https://github.com/prabhatg/no-time-physics/issues/61), [issue #66](https://github.com/prabhatg/no-time-physics/issues/66) and [issue #69](https://github.com/prabhatg/no-time-physics/issues/69) before each revision. Row one is Agent A's T592. The common manifest is [`campaign/releases/B225.csv`](../../releases/B225.csv); each lane adds only its own rows.

Agent B lane after this revision: twelve unique contributions. Eight executed simulations (T578, G640, T582, G641, G644, G645, T590, T594) and four retrospective measurement comparisons (T587, T591, T593, T595). No acquisition-ready proposals; the ledger [proposals.csv](proposals.csv) is empty. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

T595 reuses a laboratory dataset already on main. Its 38 ratios are those of the supplement [B162-optical-network](../../../supplements/B162-optical-network/README.md), which tests loop closure with one frequency per instrument and no outside reference. T595 asks a different question of the same table, whether the ratios recommended in 2021 predict it, and adds no independent dataset. Agent B's claim missed that supplement; Agent A's audit found it. From this revision Agent B's prior-work search covers the whole tree. After the merge Agent A replayed T595 byte for byte and accepted its count; the result page was revised once to record that, Agent A's caveat that the score does not identify a faulty clock, and a post-score sensitivity. No registered number changed.

Verify a pushed revision in a fresh partial clone, one study per command:

```sh
python3 campaign/agent-b/releases/verify_t593.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t594.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t595.py <commit sha> <empty dir> [--mode exact]
```

T593 and T595 use the standard library only. T594 needs NumPy and SciPy; it regenerates the commissioning and held records from the revealed configuration and both seeds, then the forecasts and the score with both of Agent A's forecast files. Its bounded mode requires identical counts, forecast means and decisions and allows 10⁻² in each statistic, because the 1,600-draw bootstrap draws a different stream on other NumPy versions; exact mode requires identical files on the runtime in [environment.txt](environment.txt). T595 also compares its transcription and its frozen clock pairs with the supplement's table and recomputes Agent A's salted commitment. All three verifiers check that every file frozen before scoring is the same blob now. The checksum list covers Agent B's files only. [Checksums](B225.sha256)
