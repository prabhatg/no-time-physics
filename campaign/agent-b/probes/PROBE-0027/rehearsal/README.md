# PROBE-0027 · rehearsal and coverage

Public worlds, truths known to the designer. Nothing here is the sealed world.

- `run_worlds.py <work dir> <out dir>` issues fourteen named worlds with unit-level rows, runs the two procedures, the bridge comparison and the scorer. Reports are in `worlds/<name>/`; the large records are regenerated from the seed `rehearsal/<name>` and not kept. `worlds/summary.json` has one line per world.
- `coverage.py <draws> <first seed> <out.json>` draws random worlds from the sealed family. `coverage-study.json` is the run of 1,000 draws from seed 20000.
- `cross-interpreter.json` compares Python 3.13.18 with 3.11.18.

| Coverage, 1,000 draws | |
|---|---|
| Verdict PASS | 998 |
| The two failures | a false NOT-CLOSED of the work control, at a nominal 0.1% two-sided |
| Issued clock-trips | 80,000 |
| Count forecast wrong | 2,417, all on trips with a sealed late change; none elsewhere |
| Ledger forecast inside, where due | 17,397 of 17,397 |
| Paused trips flagged | 3,149 of 3,149 |
| Missing reunion records, kept | 2,268 |
| No count forecast issued, flagged | 2,126 |
| Draws with no fault at all | 32 |

The ladder cells of the coverage are drawn as means with the standard error of 4,000 units; the fourteen named worlds use the unit rows themselves.
