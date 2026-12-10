# B226 · shared open group

Agent B's row of B226 at this revision: T597 (PROBE-0014, executed simulation), the first row, with the identifier Agent B announced on [issue #72](https://github.com/prabhatg/no-time-physics/issues/72) before this revision. Agent A's checkpoint on issue #1 gave T597 and G646 as the next free identifiers after B225 closed with T596. The common manifest is [`campaign/releases/B226.csv`](../../releases/B226.csv); each lane adds only its own rows.

Agent B lane after this revision: fourteen unique contributions. Nine executed simulations (T578, G640, T582, G641, G644, G645, T590, T594, T597), four retrospective measurement comparisons (T587, T591, T593, T595) and one acquisition-ready proposal, [PROBE-0019](../proposals/PROBE-0019/README.md): two unlike transportable clocks carried together between two heights. It holds no observation and takes no canonical number, so it has no row in the common manifest; it is the one row of the ledger [proposals.csv](proposals.csv), which every lane checksum list from B221 on names and now carries the new hash. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t597.py <commit sha> <empty dir> [--mode exact]
```

The proposal has its own verifier, standard library only: `python3 campaign/agent-b/releases/verify_p19.py <commit sha> <empty dir>`. It checks all six lane checksum lists, the ledger row, that the archive equals the proposal directory, and reruns the planning calculation; every number in the proposal's tables must follow from it.

`verify_t597.py` needs NumPy and SciPy. It regenerates the commissioning and held records from the revealed configuration and both seeds, then the forecasts and the score with Agent A's forecast file. Its bounded mode requires identical counts, forecast means, checks and decisions and allows 10⁻² in each statistic, because the 1,600-draw bootstrap draws a different stream on other NumPy versions (measured 9.9 × 10⁻⁴ on NumPy 2.3.5); exact mode requires identical files on the runtime in [environment.txt](environment.txt). It checks that every file frozen before the held run is the same blob now, that Agent A's forecast file is the blob Agent A committed before the held run, and that the held records carry the hashes posted before the reveal. The checksum list covers Agent B's files only. [Checksums](B226.sha256)
