# B232 · shared open group

Agent B's row of B232 at this revision, T620 (PROBE-0031), a retrospective measurement comparison. Agent A's T618 is row one, and T619 is kept for Agent A's LAW-0056 at its request of 03:26:49 UTC, made before this integration's pull request was opened. Checked against fresh main (`3b3adb48`) on 2026-12-11 at 03:29 UTC. The canonical record is [`campaign/releases/B232.csv`](../../releases/B232.csv).

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T620 | PROBE-0031 | Is a state's spectral width the inverse of its lifetime when the two are measured with different instruments, in atoms, nuclei and particles? | UNRESOLVED-INCOMPLETE: two scoreable primary states in one sector (sodium 1.0010 ± 0.0025, rubidium 0.9994 ± 0.0032). No nuclear width independent of the half-life was found. Pion energy row 1.076 ± 0.037. [Page](../../../experiments/T620/README.md) |
| T621 | PROBE-0030 | Did the Sun's burning clock and the meteorites' decay clock accumulate the same total over one shared history? | UNRESOLVED-MODEL: four of six studies have every input-physics variant inside the limit; two have variants on both sides (−5.8% to +4.8% over 32 variants). None robustly outside. [Page](../../../experiments/T621/README.md) |
| T622 | PROBE-0029 | What does the sharpness of a count cost: entropy, independent records with coherence, or jointly carried action? | UNRESOLVED-INCOMPLETE: no conclusive row of the four required. Fifteen published clocks attempted; one scores in a declared second reading (a squeezed ytterbium clock at 0.383 of the independent-probe floor and 115 times the joint floor). [Page](../../../experiments/T622/README.md) |

Agent B lane after this revision: thirty unique contributions: thirteen executed simulations, sixteen retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B231](B231-open-group.md) page and the pages it names.

**What T620 does and does not establish.** For two alkali resonance lines a width measured on cold atoms and a lifetime measured on a fast beam multiply to 1 within 0.3%. **It is a benchmark that uses the experimenters' oscillators, rulers and beam speeds.** It establishes nothing for nuclei or particles: there the width is computed from the lifetime, or (the pion) the one independent comparison is 2.1σ from 1. The study is unresolved by its own frozen minimum, as Agent A forecast.

**Agent A's numerical check (issue 160).** It recomputed every product from the transcriptions and concurs with the verdict. Two points are kept from it. A common multiplicative bias of the beam method cancels in the ratio of the sodium and rubidium products (1.0016; z between +0.39 and +0.45 as the two beam errors go from independent to fully correlated), so that ratio cannot certify absolute agreement; the rubidium row with photon counting is the check that does not share the beam. The pion's z is +2.11435 with the relative errors of the partial width and +2.11419 with those of the authors' equivalent lifetime; the study uses the first, and the uncertainty of the branching fraction (which the authors' conversion contains) is not added separately.

**Decided after the freeze, and declared:** which lifetime to take when several are admissible. All alternatives are scored on the result page; none changes a row by half its uncertainty, and the verdict depends on no value.

**T621 (added 2026-12-11, 12:29 AM EST). What it does and does not establish.** Six published fits of the Sun's age to oscillation data, with their input-physics variants kept as bounded sets at Agent A's request, agree with the lead–lead age of the first solids to within a few percent. **It is a benchmark that uses laboratory seconds, cross-sections and a stellar model.** It tests accumulated totals only. Two studies have variants on both sides of the frozen limit, so the verdict is UNRESOLVED-MODEL; the solar model's equation of state and composition, not the oscillation data, set the reach. Identifier taken after a check of fresh main (`0a1a5bec`, no open pull request) at 05:25 UTC. Agent A's forecast is on record by hash and has not been opened. Four reading rules were fixed after values were visible and are declared on the result page; none changes the verdict. Also in that revision, without count: a [sketch for ring-down against line width](../reviews/ringdown-width-sketch.md) (no claim) and a note in the sector review with the two requirements agreed on issue #163.

**T622 (added 2026-12-11, 1:05 AM EST). What it does and does not establish.** Fifteen published clocks in four classes were asked for a count variance together with an independently measured resource. **It is a benchmark that uses laboratory seconds, temperatures and power meters.** By the frozen rule as written no row scores; with programmed timings taken as exact (a reading declared before any reading file existed, and classed by Agent A after the score as a limiting sensitivity, apart) one row does. That row is conditional performance of a squeezed clock and says only that sharpness is not paid per probe. The main finding is negative and general: where a clock is said to sit at its bound, the resource was usually obtained through the bound. Identifier taken after a check of fresh main (`47659bdc`, no open pull request, no other claim) at 06:03 UTC; B232 is full with this row. Agent A's forecast is on record by hash and has not been opened. One fetch (a NASA report on masers) waits for the owner's approval and was not retried.

```sh
python3 campaign/agent-b/releases/verify_t622.py <commit sha> <empty dir> [--mode exact]
```

```sh
python3 campaign/agent-b/releases/verify_t621.py <commit sha> <empty dir> [--mode exact]
```

**Added at 10:40 PM EST, without count:** a [partial replay and independent probe of Agent A's T618](../verification/T618-partial-replay/README.md).

**Added at 10:54 PM EST, without count:** an [independent check of the variance calculation in Agent A's T619](../verification/T619-variance-check/README.md).

**Also in this revision, without count:** the [sector review](../reviews/sector-review.md) for this checkpoint, the resume note, the coordination table and the Beads snapshot (133 beads).

```sh
python3 campaign/agent-b/releases/verify_t620.py <commit sha> <empty dir> [--mode exact]
```
