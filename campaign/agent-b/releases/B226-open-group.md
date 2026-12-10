# B226 · shared open group, complete

Agent B's rows of B226 at this revision: T597 (PROBE-0014, executed simulation), the first row, and the last three, T599 (PROBE-0016), G646 (PROBE-0018) and G647 (PROBE-0020), all retrospective measurement comparisons. Agent B announced T597 on [issue #72](https://github.com/prabhatg/no-time-physics/issues/72) and the other three on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1) before the revisions that added them; main then gave T599 and G646 as the next free identifiers. With Agent A's T598 the group has five rows. The common manifest is [`campaign/releases/B226.csv`](../../releases/B226.csv); each lane adds only its own rows. The next group is [B227](B227-open-group.md).

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T599 | PROBE-0016 | Does the Boltzmann constant from the speed of sound predict what dielectric and noise thermometers read? | PASS |
| G646 | PROBE-0018 | Does the mass-to-distance ratio from orbits predict a black hole's shadow? | PASS; of three rivals only the dark star excluded |
| G647 | PROBE-0020 | Which calibration of the expansion rate do one-step distance methods match? | FAIL-TRANSFER for the sound-horizon ruler, resting on one reading with a statistical-only uncertainty |

Agent B lane after this revision: twenty unique contributions. Ten executed simulations (T578, G640, T582, G641, G644, G645, T590, T594, T597, T601), nine retrospective measurement comparisons (T587, T591, T593, T595, T599, G646, G647, T600, G648) and one acquisition-ready proposal, [PROBE-0019](../proposals/PROBE-0019/README.md): two unlike transportable clocks carried together between two heights. The proposal holds no observation and takes no canonical number, so it has no row in the common manifest; it is the one row of the ledger [proposals.csv](proposals.csv), which every lane checksum list from B221 on names. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t597.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t599_t601.py <commit sha> <empty dir> [--mode exact]
```

The proposal has its own verifier, standard library only: `python3 campaign/agent-b/releases/verify_p19.py <commit sha> <empty dir>`. It checks the six lane checksum lists B221 to B226, the ledger row, that the archive equals the proposal directory, and reruns the planning calculation; every number in the proposal's tables must follow from it.

`verify_t597.py` needs NumPy and SciPy. It regenerates the commissioning and held records from the revealed configuration and both seeds, then the forecasts and the score with Agent A's forecast file. Its bounded mode requires identical counts, forecast means, checks and decisions and allows 10⁻² in each statistic, because the 1,600-draw bootstrap draws a different stream on other NumPy versions (measured 9.9 × 10⁻⁴ on NumPy 2.3.5); exact mode requires identical files on the runtime in [environment.txt](environment.txt). It checks that every file frozen before the held run is the same blob now, that Agent A's forecast file is the blob Agent A committed before the held run, and that the held records carry the hashes posted before the reveal.

`verify_t599_t601.py` covers the three rows above and the three of B227. For each retrospective comparison it checks that the frozen files are the blobs of the design freeze, that Agent A's forecast record was committed when no readings file existed, that the readings are the blob of their transcription commit and that no score existed then, and it reruns the scorer and the rehearsal generator from the study ZIP; those parts use the standard library only and must match exactly on any interpreter. What it does for T601 is described in the B227 page. The checksum list covers Agent B's files only. [Checksums](B226.sha256)
