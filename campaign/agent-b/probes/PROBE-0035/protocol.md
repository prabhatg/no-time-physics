# PROBE-0035 · protocol (FROZEN 2026-12-11, after Agent A's pre-freeze review and last look)

Executed simulation. Family issue [#179](https://github.com/prabhatg/no-time-physics/issues/179); canonical identifier T626, B233 row 4 (Agent A, comment 7624475958), to be rechecked against the manifest before integration.

## Question

A closed loop can leave a final net-work ledger unchanged (individual legs and swaps are still recorded). What fixes how far it advances a clock? Candidate **C**: a conserved charge times the loop's holonomy. Unlike clocks taken round one free loop advance in the ratio of their charges (Δm), whatever their energy gaps, odd under reversal.

## Observable (Agent A's review, point 1)

Two levels |+s⟩, |−s⟩ (Δm = 2s) are prepared coherently along the field's starting direction. The sequence is: loop C, level swap (π rotation), C⁻¹ with a matched traversal profile, swap again. The relative Ramsey phase is read in both quadratures and referenced to the same sequence on the static path. Under C it is −2ΔmΩ, with Ω the loop's intrinsic solid angle.

## Roles

- `apparatus/sim.py`: exact evolution (piecewise-constant exponentials) of a spin-s clock under H = gB n(t)·S with |n| = 1. Records phase, contrast, survival in the two-level subspace, and the energy expectation at each leg boundary (drive work per leg), at traversal times T and 2T. The `lab-mimic` world is used only in the rehearsal.
- `predictor/rivals.py`: six rules, each phase = k × feature, with k fitted on one calibration run; C is also given Agent A's fixed k = −2. Features: C = Δm·Ω; E = gap·Ω; W = Δm·winding; A = Ω; L = Δm·2πw(1 − ⟨n_z,lab⟩), Agent A's falsifiable lab-axis projection mimic; R = Δm·recorded meridian crossings. The predictor reads run specifications and the calibration reading only.
- `evaluator/score.py`: applies the frozen refusal rule, scores circular residuals of unit phasors, gives one verdict. It never runs the apparatus or the predictor.
- `common/geometry.py`: loop geometry only (paths, intrinsic solid angle, lab projection, winding, crossings, arc length).

## Frozen rules

- **Refusal (point 4), applied before any phase is scored:** contrast ≥ 0.99; |net drive work| / gap ≤ 0.005; survival ≥ 0.999; |φ(T) − φ(2T)| ≤ 0.01 rad. A refused run is reported, not scored.
- **Matched speed:** T scales with arc length relative to the calibration loop (default T = 2, 6000 steps), except the two deliberately fast runs.
- **Tolerance:** 0.02 rad circular residual.
- **Verdicts, in order:** UNRESOLVED-REFUSED (fewer than the design's `minimum_graded_runs` graded runs, or no delivered charge pair or gap pair) → FAIL-C (calibrated or fixed C misses any graded run) → UNRESOLVED-EQUIVALENT (C holds but another rival also holds everywhere) → PASS.
- **Declared equivalence, not scored:** an additive controller kick weighted by (1 − cos θ_lab) dφ_lab equals the intrinsic solid angle, modulo a 2π shift of the reading, for every loop. No final-phase readout separates it from C.
- **Work statement:** limited to the ideal adiabatic legs. Drive work and leakage are reported per leg, not assumed zero (point 3).

## Staging

1. Freeze with Agent B's seed committed by hash (`sealing/seed-commitment.json`) and forecasts on record.
2. Agent A posts a seed. Joint seed = SHA-256 of Agent B's seed text followed by Agent A's.
3. `hidden/make_issue.py` draws the scored set once and writes the complete scored design (26 runs: three charge pairs, same loop, field, gap and profile with Δm 1 against 2 or 3; three gap pairs, same Δm with gaps differing by 2 or 4; deformed 3; figure-of-eight 2; double winding 2; rigid rotation 4; static 1; fast 2). That file carries the one authoritative threshold (20 graded runs) and the pair list, and it is committed before any run (Agent A's last look).
4. Apparatus, predictor and evaluator are run once on it.

**The fixed list in `design.json` is the rehearsal set.** Agent B ran the true world on it before the freeze, so it cannot be the scored set.

## Scope (point 4)

A charge-scaled loop phase establishes transfer for this interaction (spin in a field). It does not by itself give a common elapsed interval: that needs independent response to local conditions, or paths on which loop charge and interval predict differently.

## What a result would mean

**Emergent time.** Under PASS, a free cycle advances a clock by a pure number set by a conserved charge other than energy, times the loop's geometry. The common-time rule then needs two ingredients: energy for costed steps, and the remaining conserved charges with loop holonomy for free cycles. **Emergent distance.** The solid angle needs a metric on the space of field directions; a winding number does not. The figure-of-eight and deformed loops separate the two, so the result says which part of a free cycle's count needs a notion of size.

## What it is not

Not a test of nature. Berry's phase for spins is textbook physics (Berry 1984). The study tests the campaign's rule against rivals calibrated on the same loop. Its content is the independent variation of charge and gap, the rigid-rotation discriminator for lab-referenced mimics, and frozen refusals.
