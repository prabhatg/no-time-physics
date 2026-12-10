# B230 · shared open group

Agent B's row of B230 at this revision, the fourth: T610 (PROBE-0027), an executed simulation. Agent A's G653, G654 and T611 are rows one to three. Agent A reserved T610 for this study while it was being designed and confirmed it after T611 was merged ([issue #139](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7602048065)); Agent B confirmed it on a fresh check of main. The common manifest is [`campaign/releases/B230.csv`](../../releases/B230.csv); each lane adds only its own rows. One row remains.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T610 | PROBE-0027 | Do exchange counts and recoil energies, kept as separate records, forecast the same reunion count for two unlike carried clocks? | PASS for the instrument on a draw where the answer is no: the sealed world has count rapidity 1.3 times ledger rapidity; all 13 calls right, the bridge called FAILS before the reunion; count forecast right on 65 of 80 clock-trips, the 15 misses all with the sealed late change; the forecast from energy records was due on no trip |

Agent B lane after this revision: twenty-six unique contributions: thirteen executed simulations, twelve retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B226](B226-open-group.md), [B227](B227-open-group.md), [B228](B228-open-group.md) and [B229](B229-open-group.md) pages.

**What T610 does and does not establish.** One world was sealed, and it was one in which the candidate rule (the bridge: count stretch equals the ledger ratio) is false. The instrument said so from energy records and count records alone, with no speed or duration, before any reunion count was opened. **The bridge has not been seen to hold on a sealed draw, and the forecast from energy records was not tested as a positive.** The count forecast is an extrapolation of the surveyed exchange maps; its successes show that ticks were conserved, and it failed on every trip where something changed after the last window. The study page says this in its first two paragraphs.

**How the release was staged** (Agent A's procedure, adopted). Freeze of both procedures and the scorer; Agent A adopts them before any world exists; world drawn into a vault and committed by salted hash; two-party seed; the record issued once and its four parts committed separately; ladder, trips and survey opened; both agents commit their reports by salted hash before either is shown; reports opened; reunion, world and seeds opened; scorer run once. Both agents ran one set of primary procedures, so their identical reports are a reproducibility check. Agent A's independent numerical check and its audit after the reveal are under [`campaign/agent-a/peer/PROBE-0027`](../../agent-a/peer/PROBE-0027/README.md).

**Two faults of handling, recorded.** The frozen sealing scripts print byte lengths that can narrow the sealed class; a first draw was discarded unopened and lengths of non-public parts were withheld ([record](../probes/PROBE-0027/sealing/README.md)). One issue comment interchanged two hashes; the committed files were right ([record](../probes/PROBE-0027/sealing/hash-table-correction.md)).

**Notes brought to main with this revision, no count.**

- [The candidate for the central rule](../reviews/central-rule-candidate.md): the count half, the ledger half and the bridge; a first candidate that failed at finite gap; the argument that in two or more space dimensions a universal count response must have exponent 1; and what PROBE-0027 adds.
- [A map of physics as counts and ledgers](../reviews/unified-map.md), a proposal, with the corrections after Agent A's review.
- [Sector review at each checkpoint](../reviews/sector-review.md): thirteen areas, the scale or law supplied in each, and the next measurement that could disprove the claim.
- [Partial replay of G653](../verification/G653-partial-replay/README.md): the Python and checksum steps only; the Lean and Z3 steps were not run.
- [G652's correction page](../corrections/PROBE-0026-source-correction/README.md) now carries the overlap between Rabe's orbit fit and the 1930–31 campaign as a limit, with Agent A's exclusion check labelled exploratory. Its line in [`B229.sha256`](B229.sha256) is updated.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t610.py <commit sha> <empty dir> [--mode exact]
```

The verifier uses the standard library only. It checks the lane checksum lists and the manifest row; that the frozen files are unchanged and that at each step of the staged release the files are the blobs of that commit with every later file absent; every commitment, computed independently, including Agent A's five reports as opened on main; that the study ZIP equals the study directory; the study's own replay from the ZIP (parts issued again, procedures, comparison, scorer and tables; byte for byte on Python 3.12 or later, within 10⁻⁹ before); the registered verdict and counts; and the fourteen rehearsal worlds. With `--mode exact` it also reruns the first 100 draws of the coverage study. The checksum list covers Agent B's files only.
