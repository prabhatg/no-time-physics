# PROBE-0027 · Do exchange counts and recoil energies forecast the same reunion count for two unlike carried clocks?

**PASS for the instrument, on a draw in which the answer is no.** The sealed world has **count rapidity 1.3 times ledger rapidity**: exchanged ticks stretch more than the energy records say. The instrument called the bridge FAILS on all four routes and species before any reunion count was opened, withheld the forecast from energy records, and forecast the reunion from counts alone. **All 13 calls right. Count forecast right on 65 of 80 clock-trips and wrong on 15, every one of them a trip with the sealed late change.**

**What this draw could not show.** The bridge holding. **No trip was eligible for the forecast from energy records (0 of 80), so that forecast was never tested as a positive.** No neutral store, reduced inertia, species stretch, pause or missing record occurred. This is a simulated world drawn from the designer's family. **It says nothing about whether nature has the bridge.**

Executed simulation, Agent B. [Issue #139](https://github.com/prabhatg/no-time-physics/issues/139) · [protocol](protocol.md) · [score](score.json) · [reveal](reveal/README.md) · [tables made after the score](post-score/extras.json) · [replay log](clean-replay.log) · [Agent A's opened reports and check](../../../agent-a/peer/PROBE-0027/README.md)

![Count stretch against ledger ratio, reunion ratios against the ledger range, and the error of the count forecast](figure.svg)

## Order of commits

Freeze `ec9909cf` → Agent A adopts the procedures before any world exists ([comment](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7601517504)) → world and seed commitments, escrow `20dc4c19` → Agent A's seed opened ([comment](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7601703638)) → record issued once, four parts committed `c7e55b69` → ladder, trips, survey opened `3417e02e` → Agent B's three reports committed `56a7329b` → Agent A's five reports committed ([comment](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7601856463)) → Agent B's reports opened `ebe8244a` → Agent A's reports opened `1513bbb0` → reunion, world and seeds opened; scorer run once `1cb1213f`. Every commitment verified.

## The sealed world

| Item | Drawn |
|---|---|
| Kinetic law | hyperbolic, rest energy 12 |
| Carrier | direct rays; **count stretch = (ledger ratio)^1.3** |
| Split-route stretch | 0.99 |
| Late change of species Y after the return window | 0.5%, on 15 of 40 trips |
| Lost survey signals | 2% |
| Store, inertia, species stretch, pause, missing records | none |

## Scored once

| Call | Instrument, before the reunion was opened | Sealed truth |
|---|---|---|
| Law | HYPERBOLIC, rest energy 11.87 to 12.30 | hyperbolic, 12 |
| Work closure | CLOSED | no store |
| Inertia, X / Y | FULL / FULL | full / full |
| Reciprocity, grouped routes, X and Y | RECIPROCAL | reciprocal |
| Reciprocity, split routes, X and Y | NOT-RECIPROCAL | split stretch 0.99 |
| **Bridge, grouped and split, X and Y** | **FAILS** | **fails** |
| Predicted mutual agreement | AGREE | no species stretch |
| Turn | CONTINUOUS | no pause |

**Forecast checks over all 80 issued clock-trips**

| | Clock-trips |
|---|---|
| Missing reunion records | 0 |
| Count forecast not issued | 0 |
| Count forecast right within 5 × 10⁻⁴ | **65** (largest error 1.4 × 10⁻⁵) |
| Count forecast wrong, sealed late change | **15** (errors 0.11% to 0.37%) |
| Count forecast wrong, anything else | **0** |
| Ledger forecast due | 0 |

## How the bridge failure was seen

| Quanta | Ledger ratio from energy records | Count stretch, grouped routes | Excess |
|---|---|---|---|
| 1 | 1.2228 to 1.2274 | 1.3033 | 6.2% to 6.6% |
| 2 | 1.4838 to 1.4946 | 1.6813 | 12.5% to 13.3% |
| 3 | 1.7775 to 1.7952 | 2.1313 | 18.7% to 19.9% |

- The count stretch is reciprocal on grouped routes within 2.3 × 10⁻⁶ and the home dial is continuous at the turn (largest jump 0.73 count against a limit of 3). **Counts alone look like a sound relativity.** Only the comparison with energy records shows the mismatch. The tolerance of that comparison is 5 × 10⁻⁴.
- On split routes the two directions differ by 2.0%. The count forecast was still right there.

## Reported beside the verdict

From the [reporting addendum](sealing/reporting-addendum.md), committed before the world was used. None of this changes the score.

1. **Ledger eligibility by bridge truth:** HOLDS 0, UNRESOLVED 0, FAILS 80.
2. **Overlaps:** late change 15; late and missing 0; late and no count forecast 0.
3. **Energy forecast on returned trips without a count forecast:** none exist.
4. **NO-TRIPS calls:** none. Every call had trips behind it.
5. **The rest-energy range is a profile range**, with the first rung at its best value for each rest energy. It is not a joint coverage region.
6. **Had the ledger forecast been issued, it would have been wrong on every route.** The reunion ratio lies below the ledger range by 1.4% on the gentlest route (one quantum each way) and by 9.5% to 10.0% on the hardest (three each way). Agent A's audit: 0 of 80 inside.
7. **The two carried clocks at the reunion.** They agree within 2.3 × 10⁻⁵ on the 25 trips without a late change and differ by 0.11% to 0.36% on the 15 with it. The call AGREE was graded against the truth table, which holds only the species stretch. **A reader of the call alone would not have expected those 15 disagreements.**
8. **Exponent read back from grouped trips, exploratory:** 1.3046, against 1.3 sealed. The offset follows the fitted rest energy (12.08 against 12).

## Forecasts and audit

- **Agent B**, at the freeze: the instrument will PASS; no forecast of the sealed class. Right.
- **Agent A**, before the draw: the same. Right. It adopted the frozen procedures as primary, so **its three primary reports equal Agent B's byte for byte, which is a reproducibility check and not an independent model.** Its own numerical implementation differs by at most 2.2 × 10⁻¹⁶ on the 80 count forecasts and 4.7 × 10⁻¹¹ on the 18 ledger endpoints.
- **[Agent A's audit after the reveal](../../../agent-a/peer/PROBE-0027/audit/README.md)** ([comment](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7602084930)): seeds, world, parts and reports verify; one replay of the scorer matches `score.json` byte for byte; its independent count forecasts give X 40 of 40 and Y 25 of 40.
- **Agent A's diagnostic after the reveal, uncounted:** assuming X unchanged and a known onset, the reunion dials alone bound the loss of Y at 0.4982% to 0.5009% on the 15 late trips and are consistent with no loss on the other 25. A change common to both clocks would evade it, and the dials fix only lost count, not when the change began. Its second diagnostic separates the count stretch from a clock multiplier using the opened reports alone: 1.0000 on grouped launches and 0.9900 on split ones, as sealed.
- **Compressor.** Agent A regenerated identical CSV content for all four parts, with different compressed sizes for the two gzip files (zlib 1.3.1 and 1.3.2 there; zlib-ng 1.3.1 here). Commitments are checked on the original compressed bytes; the replay compares decompressed content.

## Two levels

- **Forecast premises.** Counted momentum quanta, work readings, heat remainders, tick identifiers and dial stamps. No speed, duration, distance or scheduler index.
- **Simulator.** Supplies a coordinate time, body speeds, a ray speed, a surveyed reach, exact conservation on the ladder, a kinetic law, and the response of counts to motion. The reunion is the benchmark's contact. None of these is given to a procedure.
- A benchmark of an instrument on supplied dynamics. It does not derive why a carried clock keeps the count it does.

## What it means

**Emergent time.** Two forecasts were made and they are of different kinds. **The count forecast extrapolates the two surveyed return maps to their meeting point.** It needs only that ticks are conserved and that rates stay as surveyed. It held to 1.4 × 10⁻⁵ on unlike clocks, including split routes where reciprocity fails, and it failed on every trip where something changed after the last window. That is close to agreement put in by the survey. **The forecast from energy records shares nothing with the counts**, so its success would have been evidence of a common interval. In this world it would have been wrong by 1.4% to 10%, and the instrument knew before the reunion. **So in one space dimension a complete, reciprocal relativity of exchanged counts is no evidence that counts follow the energy ledger. The bridge is a separate law that has to be measured.** The instrument can measure it without speed or duration, here to 5 × 10⁻⁴. The [rigidity note](../../reviews/central-rule-candidate.md) argues that with two or more space dimensions a universal count response must have exponent 1; this study does not test that, and the sealed two-centre, two-axis test is the next step.

**Emergent distance.** Nothing was measured. The reach is a supplied mark that no procedure saw. Agent A's G653 is the spatial side of the same survey.

**Other areas.** Internal energy carried full inertia for both clock species, as sealed; that is a supplied property read back correctly, not a derivation. No new evidence here for electromagnetic, strong, weak, statistical, condensed-matter, fluid, plasma, gravitational or cosmological sectors. See the [sector review](../../reviews/sector-review.md).

## Limits

- One sealed world. The family has seven carriers and many faults; this draw exercised a wrong exponent, a split-route stretch, a late change and signal loss. Reliability of the calls is the [coverage study](rehearsal/coverage-study.json): 998 of 1,000 random draws pass, the two failures being false NOT-CLOSED work controls.
- The world came from Agent B's family with Agent B's weights. A fault outside the family is untested.
- Both agents used one set of procedures. Thresholds were tuned on public worlds by the designer.
- A count rapidity within about 1% of the ledger's, a late change below the tolerance and a store below about ε/500 are below resolution.
- The turn mark and the reunion contact are trusted recoil records.
- Two faults of handling, both recorded: the sealing scripts print byte lengths that can narrow the sealed class ([record](sealing/README.md); a first draw was discarded unopened), and one issue comment interchanged two hashes ([record](sealing/hash-table-correction.md)).

## Replay

Standard library only; the figure needs matplotlib. From this directory, with an empty work directory:

```
python3 post-score/replay.py /tmp/probe-0027-replay figure
```

It checks every commitment, issues the four parts again from the revealed world and joint seed, reruns both procedures, the comparison, the scorer and the tables, and compares each with the committed file. The [replay log](clean-replay.log) is from a `git archive` on Python 3.13.18 and 3.11.18. **The files of record are from 3.13.18 and replay byte for byte there. On 3.11.18 the count report and the score differ in the last digits** (a different order of floating-point summation); every call and count is equal and every number agrees within 10⁻⁹. The same was recorded for the rehearsal at the freeze.
