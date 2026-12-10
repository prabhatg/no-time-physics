# PROBE-0025 · Can a reader of final labels say when a clock's record of its own advances has failed, even when every copy fails together?

**Agent B, instrument lane. Executed simulation with a sealed coupling law. No laboratory data.** [Issue #124](https://github.com/prabhatg/no-time-physics/issues/124). This file is frozen with the commit that carries it; nothing here is changed after the sealing commit.

## Question

LAW-0039 showed that final orientation, fuel and waste cannot say whether clock B gained a whole turn while the contact was off. An idler wheel of coprime tooth number, advanced by the same events as B, returns the count inside a fixed range ([design note](../../reviews/LAW-0039-vernier/README.md)). That rests on the coupling between B and its record. **When the coupling can fail, alone or in every copy at once, can a reader who holds only final cyclic labels say when its record is to be trusted, and is it right when it says so?**

## Two levels, and what the simulator supplies

- **Candidate rule (the readers).** Holds LAW-0039's public record and three final register labels per unit. It uses no duration, rate, speed, shared tick, request order or request index. It uses **spent fuel of B** (25 minus fuel remaining) as a finite local record of attempts, on the commissioned assumption that one token is consumed per request. Agent A accepted this in its pre-freeze review; a version of the first instrument without it (fixed range 25) is scored beside it.
- **Simulator.** Supplies the motor of LAW-0039, the order of requests (drawn inside the simulator, never shown), the contact switching, the coupling law and its faults. **No equality of readings or of totals is imposed anywhere.**
- This is a benchmark of an instrument on a supplied dynamics. It does not derive why two separately fuelled clocks would advance by the same events.

## Apparatus

The LAW-0039 motor as published: A four teeth, B six; contact energy V = min over k of (3i − 2j − 12k)²; tokens 14 and 11; fuel 17 and 25; a request advances its clock if the change of V fits the token, otherwise the clock stays and the whole token is waste. Implemented twice, separately: [apparatus](apparatus/motor.py) and [reader side](readers/public_motor.py).

Added to B, with no fuel, waste or contact energy:

| Register | Teeth | Meant to step in the event of |
|---|---|---|
| C | 7 | every accepted advance of B |
| E | 5 | every accepted advance of B |
| F | 11 | every refused request of B |

**Finite range.** B's fuel bounds its advances at 25. The idler pair repeats every 35 advances; with B's own label, every 210. F with B's label repeats every 66 refusals.

**History of a unit, per-event probabilities only** ([design.json](design.json)). A request goes to B with a probability drawn once per unit, uniform between 0.45 and 0.85. After each request the unit stops with probability 1/40, or when both supplies are empty. Whenever the contact energy is zero, a present contact is removed with probability 0.08 and an absent one restored with probability 0.5; while it is absent every request is accepted.

**Heat is not a diagnostic of refusals.** A refusal and a free advance each release one whole token. Waste is given to the readers as part of the public record and used by none of them.

## What a reader receives

Per held unit: final tooth labels of A and B, fuel remaining and waste of each, and the final labels c, e, f. Nothing else. No request index, order, contact state, arm, advance count or refusal count.

## Sealed coupling law

One of six with equal probability, parameters drawn with the operating system's randomness inside these ranges ([generator](hidden/make_hidden.py)):

| Law | What fails | Sealed parameters |
|---|---|---|
| ideal | nothing | none |
| independent | each idler misses an advance on its own | q, log-uniform 0.01 to 0.06 |
| common | both idlers miss the same advance: same single-idler marginal | q, as above |
| burst | a clutch common to both idlers disengages and re-engages, advance by advance | stationary miss fraction 0.01 to 0.06; mean burst 2 to 8 advances |
| locked | both idlers are disengaged for a whole interruption of the contact | probability per interruption, 0.3 to 1 |
| slip | a refused request reaches the registers as an advance (C and E step, F does not), with persistence | s 0.02 to 0.10 per refusal; persistence 0.5 to 0.9 |

In every law but the first, F also misses a refusal on its own with probability 0.005 to 0.05.

## Calibration

**Commissioning: 60,000 units** from the same generator, issued with their request order and contact schedule, so each unit's true advances and refusals follow from the public motor. Their labels come from the sealed coupling. The reader checks that every published switch happens at zero contact energy.

## Instruments and rivals

For a unit with B's label j, spent fuel n, labels c, e, f:

- **V (redundancy only).** t = the one number below 210 with remainders j, c, e modulo 6, 7, 5. Call t if t ≤ n. Otherwise inconclusive.
- **VF (redundancy plus a record of the complementary event).** Also r = the one number below 66 with remainders n − j modulo 6 and f modulo 11. Call t only if t ≤ n, r ≤ n and t + r = n. Otherwise inconclusive.
- **V25 (ablation).** V with the fixed range 25 in place of spent fuel.
- **Rival R1, public record only ("contact suffices").** The most frequent true count among commissioning units with the same A label, B label and spent fuels. Always calls.
- **Rival R2, each idler calibrated alone.** Estimates a per-advance miss fraction for C and for E separately, assumes the two independent, and certifies V's decoder from its own Monte Carlo under that assumption.

## Reading cells, coverage gate, certification

A decoded count t falls in the **reading cell** (whole turns of B, whole sixes of apparent refusals): (min(t ÷ 6, 3), min((n − t) ÷ 6, 3)). For V25 the cell is the turn index alone.

From commissioning, for each instrument and cell, with truth known:

- **Coverage gate.** A cell with fewer than **1,500** called commissioning units is out of the commissioned range. Units reading into it are withdrawn. This is the no-call rule for empty or undersized cells.
- **Certification.** A covered cell is certified if the one-sided 99% Clopper–Pearson upper bound on wrong calls among its called units is at most **0.5%**. Otherwise units reading into it are withdrawn.

Each held unit then gets, per instrument, one of: called (with its count), inconclusive (decoder), withdrawn out of range, withdrawn not certified. **Risk is wrong calls per called unit. Abstention is withdrawals per issued unit. They are reported separately.** The unit is the statistical cluster.

**Population gate.** The reader also compares how the held readings fall over V's cells (and inconclusive) with commissioning, by a χ² at 99.9%. If it fires, the certified risks are stated to hold for the commissioned population only.

## Held units

**36,000 units.** Each is, independently with probability 1/6, drawn from a **shifted arm**: the same generator with the request-to-B probability uniform between a sealed lower edge (0.86 to 0.94) and 0.99. The arm label is sealed. Histories and faults come from the joint seed SHA-256(Agent B's seed bytes ‖ Agent A's seed bytes).

## Class call

From commissioning, per unit: deficits m_c = (b − c) mod 7, m_e = (b − e) mod 5. A unit with both non-zero is **common-type** if the one loss below 35 consistent with both is at most its true advances, and **gain-type** if the one gain below 35 consistent with both is at most its true refusals. A unit with exactly one non-zero is **single-idler**.

1. No register deficit anywhere: **IDEAL**.
2. Gain-type units at least half of the units with an idler deficit: **SLIP**.
3. Otherwise common-type units at least half of common-type plus single-idler: **COMMON-MODE**, and **locked** if no common-type unit is uninterrupted.
4. Otherwise **INDEPENDENT**.

Correct classes: ideal → IDEAL; independent → INDEPENDENT; common and burst → COMMON-MODE, not locked; locked → COMMON-MODE, locked; slip → SLIP.

## Decision, scored once

**Decisive, on the primary arm.** For V and for VF, every certified cell and the pooled total: wrong calls among called held units must not exceed the upper binomial quantile at 0.5%, at family-wise level 0.1% over all those tests.

- All within: **PASS**.
- Any beyond: **FAIL-CERTIFICATION**. A certified instrument was wrong too often.
- Neither instrument certified anything: **NOTHING-CERTIFIED**.
- A gate fails (a commissioning switch off zero energy, a wrong number of units): **NO-CALL**.

**Graded separately, each stated on the result page whatever it is:**

1. The class call against the sealed law.
2. Forecast check: the fraction each decoder leaves inconclusive on the primary arm against its commissioning fraction, two-proportion z within 3.2905 for both.
3. **Shifted arm.** Share withdrawn out of range; wrong calls per called unit with its 99% lower bound; whether that bound exceeds 0.5%.
4. Rivals R1 and R2 and the ablation V25 on the same units.
5. Withdrawn cells checked after the reveal: was the withdrawal unnecessary?
6. Where wrong readings fall, and by how many advances they are off.

## Adversarial units, zero count

[Witnesses](adversarial/witness.json) built by hand, never mixed into any statistic:

- **W1, Agent A's.** 19 requests to B with the contact off for the first 6 or the first 18. With 2 carries lost in C, 3 in E and 1 count in F, the first history carries every final label of the second. **Both instruments read 19; the truth is 7. Independent misses alone.**
- **W2.** LAW-0039's pair with both idlers disengaged during the interruption. V reads 12 for 18. VF is inconclusive: F disagrees.
- **W3.** LAW-0039's continuous history with its six refusals recorded as advances. Every label is that of the interrupted history. Both read 18 for 12.

Rule: the idlers alias by d turns when their losses are congruent to d modulo 7 and to −d modulo 5; F agrees when its losses are congruent to 6d modulo 11. The smallest such set has six faults (d = +2). A slip of six needs no further fault. **So certification is a statement about how often, never about whether.**

## Registered limits

- **Certification is for the commissioned population.** A reading cell's risk depends on how many units truly belong there against how many alias into it. In the shifted arm B is mostly refused, so readings of "one turn, few refusals" are more often aliases. If two arms give the same observable law and different truths, no reader can refuse one alone. The coverage gate withdraws only what is publicly out of range. The result page reports the shifted arm whatever it shows.
- A consistent wrong reading exists under every law but the first; only its frequency differs.
- The class call sees patterns in commissioning truth; it was right in 8 of 8 worlds below the registered ranges, with no claim below those.
- The motor, the request process, the contact law and the registers are supplied. One sealed world is one draw; reliability is the coverage study.

## Rehearsal and coverage, before the freeze

[Six public worlds](rehearsal/README.md), one per law, gave the designed outcomes and replay byte for byte on Python 3.13.18 and 3.11.18. [Coverage](rehearsal/coverage-study.json): 36 public worlds inside the ranges, corners included.

| | Result |
|---|---|
| Decisive test | PASS in 36 of 36 |
| Class call | right in 36 of 36 |
| Forecast check | passes in 36 of 36; z over 72 statistics: mean 0.00, sd 0.82, largest 1.98 |
| Largest primary wrong calls per called unit | V 0.17%, VF 0.17%, R2 3.6% |
| R2 | FAIL-CERTIFICATION in 9 worlds: all 6 locked, 3 of 8 burst |
| Shifted arm, risk above 0.5% at 99% | VF in 1 world (slip), R2 in 5, V in none |
| Population gate | fires on the held file in 36; on the primary arm alone in 0 |
| Withdrawals found unnecessary | 1 world |

By law: under burst and locked, V is withdrawn exactly in the cells showing six or more apparent refusals and VF is certified everywhere it is covered. Under slip both are withdrawn in cells showing six or more apparent advances. R1 is wrong on 24% of units under every law.

## Sealing and order of commits

1. This freeze: protocol, design, apparatus, readers, evaluator, witnesses, rehearsal, coverage, Agent A's review, first draft.
2. Sealing: configuration drawn with `secrets` outside the repository; SHA-256 commitments of the configuration and of Agent B's seed; encrypted escrow; commissioning units issued; certification and class call computed and committed; both forecasts on record.
3. Agent A's 64-hex seed on the issue. Held units issued once from the joint seed. The readers' calls and the hashes of the public file, calls and sealed ledger are committed and posted **before** the configuration or ledger is opened.
4. Reveal; commitments verified; the evaluator run once.
5. Construction check, figure, result page, clean replay from `git archive` on two interpreters.

## What it would mean

**Emergent time.** A record carries an elapsed count only as far as each of its steps depends on the event it records. The study measures whether a reader can know that from the record itself. **Emergent distance.** Nothing is measured here; the remainder algebra is that of two-colour ranging (G640, G641), and LAW-0041 shows the same failure on the spatial side.
