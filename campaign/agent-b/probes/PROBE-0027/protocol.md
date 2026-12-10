# PROBE-0027 · Do exchange counts and recoil energies forecast the same reunion count for two unlike carried clocks?

Agent B. Executed simulation with one sealed world. [Issue #139](https://github.com/prabhatg/no-time-physics/issues/139), milestone 51. Intended T610 in B230. Peer: Agent A, who reviewed three versions before this freeze and will commit its own forecast tables. **This file and everything listed under "Frozen here" are fixed before any world is drawn.**

## Question

A clock is carried out and back on one guide while an identical clock stays home. Two records are kept that share nothing: **energy records** from a recoil ladder, and **count records** of tick signals exchanged early on each leg. Does each record alone forecast the ratio of carried to home count at the reunion, do the two forecasts agree, and do two unlike clocks on one carrier agree with each other?

The agreement of the two forecasts is the **bridge**: the stretch of exchanged ticks equals the ledger ratio D = (E + cP)/m. The candidate for the central rule is that the bridge holds ([review note](../../reviews/central-rule-candidate.md)).

## Two levels

- **Forecast premises:** counted momentum quanta, work readings, heat remainders, tick identifiers and dial stamps. No speed, no duration, no distance, no scheduler index.
- **Simulator:** the trips are generated on a supplied benchmark with a coordinate time, body speeds, a ray speed and a surveyed reach (`apparatus/world.py`). None of these is given to a procedure. The reunion is the benchmark's contact; it is never computed from the reception maps. The ladder supplies exact conservation of energy and momentum quanta and a kinetic law.
- **What a pass can show:** that each record is sufficient, and that the instrument tells the sealed worlds apart. It cannot show that nature has the bridge. The sealed rivals with count rapidity different from ledger rapidity are one-dimensional rivals; in two or more space dimensions a universal response of that kind is not self-consistent ([note](../../reviews/central-rule-candidate.md)).

## Frozen here

`design.json` (every constant), `apparatus/` (world, issue, seal), `hidden/make_hidden.py`, `procedures/` (common, energy_only, count_only, combine), `evaluator/score.py`, `rehearsal/` (scripts, fourteen public worlds with truths, the coverage study), `first-design/`, `peer/`, and this protocol.

## Apparatus

**Recoil ladder (energy records).** A field cell releases 9 ε and gives a fresh carrier n momentum quanta in one transfer, n = ±1, ±2, ±3; its partner takes −n. The carrier holds clock species X and Y, both in the ground state (state g) or one of them excited (states X, Y; rest gaps 0.6 ε and 0.25 ε, public). 4,000 units per cell. Each unit records ratchet steps of ε/2, a calorimeter remainder with noise 0.02 ε, signed counter-impulse counts on carrier, partner and mount, and a status. **Work left = ε/2 × steps + remainder.** The first rung is ε/4 by definition of ε. Two control cells release 4 ε for two quanta, in one transfer and as 1 + 1 on one pair; their difference is the absolute work closure.

- **Null readings.** A count is the number of standard counter-impulses that bring a body to rest, with a working detector, probes one count either side of the null, an independent stop record and a distinct "missing" status; taken on a matched copy of the unit. In the simulation this is the true count with a miscount probability of 0.002 and a missing probability of 0.001. A unit whose three counts do not sum to zero, or whose carrier count is not n, is excluded and counted.
- **Sign conventions.** n positive is outward on the guide. Work is positive when delivered to the ratchet. The excitation energy of a state is booked once, in the release.

**Trips (count records).** 40 trips. The carrier receives n_out quanta, in one transfer or split, travels to a stop, receives the reversing transfers and returns at n_back. **Branch preparation: both clocks are started after the first transfer by an exciter riding with the carrier, so both internal branches share one path.** Home holds identical clocks X and Y. At rest X ticks 5 times per 3 ticks of Y.

- Every tick sends a signal carrying its identifier, the sender's own count. The receiver stamps it on its own dial of the same species, read to 1/64 tick. Each dial has one unknown zero offset per trip.
- **Survey windows, fixed in advance:** `oh` home stamps of carried identifiers 50 to 1049; `oc` carried stamps of home identifiers from 50, at most 1,000, kept only while the stamp is below 0.8 of the turn mark; `ph` home stamps of the 1,000 carried identifiers ending 20 before the turn mark; `bh` home stamps of the 1,000 carried identifiers starting 20 after it; `bc` carried stamps of 1,000 home identifiers starting 20 after the first one received on the return leg. The turn mark is the carried count at the reversing transfer, a recoil record. **No window touches the reunion.**
- The reunion is the stop of the carrier at home, a recoil record. Both dials are read there.

## Records

| File | Part | Columns |
|---|---|---|
| `ladder.csv.gz` | public, energy | state, n, route, unit, steps, remainder, carrier, partner, mount, status |
| `trips.csv` | public, count | trip, n_out, n_back, split, turn_mark_X, turn_mark_Y |
| `survey.csv.gz` | public, count | trip, species, log, id, stamp |
| `reunion.csv` | sealed | trip, species, carried, home, returned, late, pause |
| hidden world | sealed | law, rest energy, carrier, and the faults below |

## Sealed family

One world, drawn by `hidden/make_hidden.py` from the operating system's random source with the weights in `design.json`. Items are independent.

| Item | Values | What it attacks |
|---|---|---|
| Kinetic law | hyperbolic at rest energy 1.5, 3, 6 or 12 (0.7); quadratic (0.2); linear (0.1) | law call |
| Carrier | direct rays with count rapidity λ times ledger rapidity, λ = 1 (0.4), 0.9, 1.1, 1.3; classical medium; slow medium; no stretch | bridge, reciprocity |
| Neutral store on reuse | none, ε/40, ε/4 | absolute work closure (Agent A's witness) |
| Inertia participation | full, or 0.5 or 0.8 for one species (0.3) | fixed-momentum gap |
| Species stretch | none, or 0.97, 0.99, 1.01 for one species (0.25) | reciprocity, mutual agreement |
| Split-route stretch | none, 0.99, 1.02 | bridge on split routes |
| Late change of species Y after the return window | none; 0.5% or 2% on 30% of trips | count transfer |
| Pause of the carried clocks at the turn | none; 40 benchmark units on 30% of trips | continuity at the turn |
| Missing reunion records | none, 5%, or tied to the late change | selection |
| Lost survey signals | none, 2% | count conservation in the windows |

## Procedures

- **Energy-only** (`procedures/energy_only.py`, input `ladder.csv.gz`). Cell means and standard errors from units that pass the count checks. Kinetic energies K(n) averaged over ±n. Fit of the two-parameter hyperbolic family, which has the quadratic law and the linear law as limits. **Range of the rest energy: χ² within 9 of its minimum.** Law call NONE if the minimum exceeds 13.82. Work closure at 3.29 standard errors. Inertia: the fixed-momentum gap of each species against the family's full-inertia range, at 3.89; in the quadratic limit the gaps give a rest energy per species, compared at 3.29. Output: the ledger ratio D(n) as a range, and for every (n_out, n_back) the range of (D₁ + D₂)/(1 + D₁D₂).
- **Count-only** (`procedures/count_only.py`, inputs `trips.csv`, `survey.csv.gz`). Least-squares lines through each log. Stretches a (home count per carried tick received) and b (carried count per home tick received) on each leg. Reciprocity: |a/b − 1| ≤ 2 × 10⁻⁴. Jump of the home dial at the turn mark from `ph` and `bh`: at most 3 counts. **Forecast: the intersection of the two return maps `bh` and `bc`, as carried over home.** With no net stretch on the return leg the maps are parallel: the forecast is the rate ratio if both legs have one rate and no jump, otherwise none is issued. A log with fewer than 50 receptions gives no call. Mutual agreement of X and Y: forecasts equal within 5 × 10⁻⁴.
- **Bridge** (`procedures/combine.py`, inputs the two reports). Per species and route class: HOLDS if every measured stretch lies in the ledger range within 5 × 10⁻⁴, the leg is reciprocal, and the range half-width is at most 1%; UNRESOLVED if it lies inside a wider range; FAILS otherwise.
- Neither procedure reads the other's input. Neither reads a reunion count.

## Calls, truth and verdict

Thirteen calls: law; work closure; inertia; reciprocity and bridge for each species on grouped and on split routes; predicted mutual agreement; turn. The truth of each for a given world is `apparatus/world.truth`. In the quadratic limit the ladder bounds the slope from one side only, and UNRESOLVED is the correct bridge call.

**Forecast checks, on every issued clock-trip:** missing reunion records are counted, never dropped; a count forecast is right within 5 × 10⁻⁴; the ledger forecast is due where the bridge truly holds and the trip has no late change and no pause, and is right when the reunion ratio lies in its range.

**Verdict: PASS** when every graded call is right, no count forecast is wrong on a trip without a sealed late change, and every due ledger forecast is inside. Otherwise **FAIL**, with the wrong items listed. The sealed world's own bridge truth is reported beside the verdict. One study, one count.

## Staged release (Agent A's procedure, adopted)

1. This freeze. Agent A commits its own forecasting procedures, or adopts these, before any world exists.
2. Agent B draws the world into a vault outside the repository and commits its salted hash. Agent B does not open it.
3. Joint seed: SHA-256 of Agent B's seed followed by Agent A's, both committed by hash first.
4. `apparatus/issue.py` generates the complete record once. `apparatus/seal.py` commits ladder, trips, survey and reunion separately with independent salts.
5. Opened: ladder, trips and survey. Both agents run the procedures and **each commits both forecast tables before either is shown.**
6. Opened in order: forecast tables; reunion; the world and the seeds. Commitments are verified. `evaluator/score.py` runs once.
7. Later analysis is kept apart from the registered score.

## Forecast of Agent B, before any world exists

The instrument will PASS: every graded call right, no wrong count forecast outside sealed late-change trips, every due ledger forecast inside. Basis: the coverage study below. I make no forecast of the sealed class; it is a random draw.

## Rehearsal and coverage

- Fourteen named worlds with unit-level rows, truths revealed: `rehearsal/worlds/summary.json`. All fourteen PASS. A count rapidity 1% off is called FAILS by the bridge alone; a store of ε/500 was caught; a late change of 0.02% was not, and cannot be.
- Coverage on 1,000 random draws: `rehearsal/coverage-study.json`. Ladder cells drawn as means with the unit rows' standard error; everything else as frozen.

## Limits

- One sealed draw. Most draws carry several faults; a draw with none is possible.
- A late change below the count tolerance, a store below about ε/500, and a count rapidity within about 1% of the ledger's are below resolution.
- The reunion contact and the turn mark are taken as trusted recoil records. Agent A's G653 shows what an untrusted registration can do.
- The coverage tunes nothing on the sealed world, but its thresholds were tuned on public worlds by the designer.

**Emergent time:** tests whether a carried clock's count is fixed by exchange counts and, separately, by energy records. **Emergent distance:** none; the reach is a supplied mark and no procedure sees it.
