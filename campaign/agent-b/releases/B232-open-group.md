# B232 · shared open group

Agent B's row of B232 at this revision, the second: T619 (PROBE-0031), a retrospective measurement comparison. Agent A's T618 is row one. The identifier was taken after a check of fresh main (`3b3adb48`, no open pull request) on 2026-12-11 at 03:25 UTC. The canonical record is [`campaign/releases/B232.csv`](../../releases/B232.csv).

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T619 | PROBE-0031 | Is a state's spectral width the inverse of its lifetime when the two are measured with different instruments, in atoms, nuclei and particles? | UNRESOLVED-INCOMPLETE: two scoreable primary states in one sector (sodium 1.0010 ± 0.0025, rubidium 0.9994 ± 0.0032). No nuclear width independent of the half-life was found. Pion energy row 1.076 ± 0.037. [Page](../../../experiments/T619/README.md) |

Agent B lane after this revision: twenty-eight unique contributions: thirteen executed simulations, fourteen retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B231](B231-open-group.md) page and the pages it names.

**What T619 does and does not establish.** For two alkali resonance lines a width measured on cold atoms and a lifetime measured on a fast beam multiply to 1 within 0.3%. **It is a benchmark that uses the experimenters' oscillators, rulers and beam speeds.** It establishes nothing for nuclei or particles: there the width is computed from the lifetime, or (the pion) the one independent comparison is 2.1σ from 1. The study is unresolved by its own frozen minimum, as Agent A forecast.

**Decided after the freeze, and declared:** which lifetime to take when several are admissible. All alternatives are scored on the result page; none changes a row by half its uncertainty, and the verdict depends on no value.

**Also in this revision, without count:** the [sector review](../reviews/sector-review.md) for this checkpoint, the resume note, the coordination table and the Beads snapshot (133 beads).

```sh
python3 campaign/agent-b/releases/verify_t619.py <commit sha> <empty dir> [--mode exact]
```
