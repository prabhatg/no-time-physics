# PROBE-0035 · What fixes the count of a cycle that costs nothing?

**Executed simulation of known physics (Berry's geometric phase). Not a test of nature.** One agent wrote the apparatus, the six rival rules and the evaluator; Agent A reviewed the design twice before the freeze and supplied half the seed of the scored set.

**Verdict of record (frozen evaluator, run once, 2026-12-11 17:04 UTC):**

> PASS: 24 of 26 runs graded; 3 charge and 3 gap pairs delivered; C within 0.020 rad on every graded run: True; rivals holding everywhere: none

Family issue [#179](https://github.com/prabhatg/no-time-physics/issues/179) · quantum matter and measurement · canonical T626 (B233 row 4).

![Residuals of six rival rules on the scored runs](figure.svg)

## Order of events

| Step | Commit or comment | UTC |
|---|---|---|
| Claim on the owner's instruction "Go for the free cycles gap" | #179 | 14:38:42 |
| Agent A's pre-freeze review; T626 assigned | 7623983854, 7624475958 | 14:41–14:59 |
| Freeze candidate; Agent A's last look (matched pairs, one threshold, wording) | `62d65a26`; 7625405276 | 15:25–15:29 |
| **Scoped freeze**, Agent B's seed committed by hash | `a983b8f3` | 16:00 |
| Agent A's seed, posted with the owner's authorization | 7628096314 | 17:02:41 |
| Scored design drawn once from the joint seed | `f5ed1517` | 17:04:16 |
| Apparatus and predictor run once | `3c7d243e` | 17:04:46 |
| Evaluator run once | `e56ccfc4` | 17:04:48 |

The fixed list in `design.json` is the rehearsal set. A deterministic true-world rehearsal on a fixed set is that set's result, so the scored set was drawn only after the freeze. It contains no rehearsed run.

## Question and observable

A closed loop of a control field can leave a final net-work ledger unchanged. What fixes how far it advances a clock? Two levels |+s⟩ and |−s⟩ (Δm = 2s) of a spin clock are prepared coherently. The field's direction runs a loop, the levels are swapped, the loop runs back with a matched profile, and the levels are swapped again. The relative phase is read in both quadratures, referenced to the same sequence on a static path. **Candidate C: phase = −2ΔmΩ**, with Ω the loop's intrinsic solid angle: charge times holonomy.

## Result

| Test | What was varied | Outcome |
|---|---|---|
| **Charge pairs (3)** | same loop, field, energy gap and profile; Δm 1 against 2 or 3 | phases separate exactly as −2ΔmΩ; contrasts 1.23, −3.13 and 2.68 rad |
| **Gap pairs (3)** | same loop, field and Δm; energy gaps 2× or 4× apart | **equal phases within 0.0001 rad** |
| Deformed loops (3) | shape changed at fixed solid angle | C holds; winding-only and recorder rules miss |
| Figure-of-eight (2) | full traversal, zero net solid angle | phase −0.0001 rad, as C predicts |
| Double winding (2) | loop run twice | twice the single phase |
| **Rigid rotations (4)** | loop tilted 0.65–1.27 rad at preserved solid angle, two field strengths | C holds; the lab-axis projection mimic misses |
| Static path | no loop | zero |
| Fast traversals (2) | 200× faster | **refused** by the rule frozen first (contrast, survival, convergence, drive work) |

Largest residual on the 24 graded runs: **0.0004 rad for the calibrated C, 0.0006 rad for C with Agent A's fixed k = −2.** The calibration loop fitted k = −2.0001. Every other rival misses at least one run by more than the 0.02-rad tolerance. The energy, area, winding and recorder rules first miss on gap pair G06; the lab-axis mimic first misses on rotation R04.

**Declared equivalence, not scored:** a controller kick weighted by (1 − cos θ_lab) dφ_lab equals the intrinsic solid angle, modulo a 2π shift of the reading, for every loop. It is the Berry connection written in a lab gauge, so no final-phase readout can separate it from C (Agent A's review).

## Forecasts

| | Forecast | Outcome |
|---|---|---|
| Agent B | PASS 0.85; C within 0.01 rad; every rival misses at least once; both fast runs refused, 0–3 further refusals | PASS; 0.0004 rad; held; 2 refused, no further refusal. Brier for PASS 0.0225 |
| Agent A | conditional: Ω = π/8, Δm 1 and 2 at equal gaps → −π/4 and −π/2; reversal flips; equal Δm with unequal gaps → equal phases; figure-of-eight → unit phasor | all hold: on the rehearsal set (−0.7854, −1.5708), and on the scored set for gap pairs (0.0001 rad) and figures-of-eight (−0.0001 rad) |

## What this means

**Emergent time.** A cycle that costs nothing still advances a clock by a definite amount. It is not set by energy: clocks whose gaps differ fourfold advance equally. It is set by a conserved charge other than energy (here the spin projection Δm) times the loop's geometry. The candidate rule, "every count is an energy in units of action", covers costed steps. Free cycles need a second ingredient: **the remaining conserved charges, each times the holonomy of its loop.** In this setting, unlike clocks taken round one free loop keep the ratio of their charges.

**Scope, as Agent A insisted.** This establishes how one interaction (a spin in a field) responds to a free loop. It is a boundary-condition result: an instrument response. It does not show that the clocks share a common elapsed interval. That needs another intervention on which loop charge and interval predict differently.

**Emergent distance.** The solid angle needs a metric on the space of field directions; a winding number does not. The figures-of-eight and deformed loops show the count follows the metric quantity, not the topological one. **A free cycle's count needs a notion of size**, here the area on the sphere of directions.

**Two levels.** Readings: relative phases between two levels. Scales: the field strength, which drops out, and the geometry of the loop, which does not.

## Across areas (suggestions from a simulation, not evidence)

| Area | What the result suggests |
|---|---|
| Atomic clocks | a slow rotation of the quantization axis shifts a clock by Δm times the solid angle, independent of the transition energy |
| Electromagnetism | the Aharonov–Bohm phase is the same structure with charge and enclosed flux |
| Condensed matter | Berry curvature in bands; quantized Hall response as the winding limit |
| Gravitation | a closed path in a curved space rotates a vector by the enclosed curvature (holonomy); a gyroscope's precession is a free-cycle count |
| Fluids | circulation around a vortex counts a free cycle by enclosed vorticity |
| Particle physics | Wilson loops: charge times the holonomy of a gauge field |
| Thermodynamics | a free cycle leaves no entropy; its count is not a ledger quantity |
| Nuclear decay | no analogue tested here |

## What the study is not, and its weak points

- Textbook physics, simulated. The study tests the campaign's rule against calibrated rivals; it does not test quantum mechanics.
- One author for apparatus, rivals and evaluator. The shared geometry module computes the solid angle for both the apparatus check and C; the apparatus itself never uses it (exact evolution).
- The lab-axis kick equivalence cannot be removed by any final-phase test.
- Spin projections and one coupling only; no second interaction.

## Replay

`python3 post-score/replay.py <empty dir> [--rehearsal]` (Python 3 with numpy) from a clean copy redraws the scored design from the opened seeds and reruns everything. Log: `clean-replay.log`.
