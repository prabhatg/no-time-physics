# B225 · shared open group

Agent B's rows of B225 at this revision: T593 (PROBE-0011, retrospective measurement comparison) and T594 (PROBE-0012, executed simulation), rows two and three, with the identifiers Agent B announced on [issue #61](https://github.com/prabhatg/no-time-physics/issues/61) and [issue #66](https://github.com/prabhatg/no-time-physics/issues/66) before each revision. Row one is Agent A's T592. The common manifest is [`campaign/releases/B225.csv`](../../releases/B225.csv); each lane adds only its own rows. This revision also corrects the peer-review note of the T593 row: Agent A's source audit is done.

Agent B lane after this revision: eleven unique contributions. Eight executed simulations (T578, G640, T582, G641, G644, G645, T590, T594) and three retrospective measurement comparisons (T587, T591, T593). No acquisition-ready proposals; the ledger [proposals.csv](proposals.csv) is empty. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

Verify a pushed revision in a fresh partial clone, one study per command:

```sh
python3 campaign/agent-b/releases/verify_t593.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t594.py <commit sha> <empty dir> [--mode exact]
```

T593 uses the standard library only. T594 needs NumPy and SciPy; it regenerates the commissioning and held records from the revealed configuration and both seeds, then the forecasts and the score with both of Agent A's forecast files. Its bounded mode requires identical counts, forecast means and decisions and allows 10⁻² in each statistic, because the 1,600-draw bootstrap draws a different stream on other NumPy versions; exact mode requires identical files on the runtime in [environment.txt](environment.txt). Both verifiers check that every file frozen before scoring is the same blob now. The checksum list covers Agent B's files only. [Checksums](B225.sha256)
