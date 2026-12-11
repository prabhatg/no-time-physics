# PROBE-0038 · protocol (fringe spacing against a same-grid reference arm)

Executed simulation; quantum optics and emergent distance, with the T628 count channels. Family issue [#189](https://github.com/prabhatg/no-time-physics/issues/189), milestone 62.

- Identifier cleared by Agent A on #187 (7634112398), with its pre-freeze review in Lean and Z3 (`1ba834e4`).
- Cases and scoring agreed on #189 (7634661624).
- Agent A's independent reader is at `94d33b5c` (7634802524).
- [First design](first-design/README.md).

## Question

T628 left an exact collision: count-channel gains (1, r, r²) equal a change of scale. Does a fringe-spacing channel, read against a reference arm on the same detector grid and light, recover every gate's scale ratio a_gate/a_ref and both clocks? Does it survive a stateful detector with background, and fail exactly where the reference arm itself is co-scaled?

## Roles

- **Agent B:** generator, sealed holdout and evaluator, written from `design.json`.
- **Agent A:** reader and forecasts. Its reader runs on `issue/public.json` only, and it commits per-gate fringe scales and both clocks for every route (F, E1, E2, volume_only) before anything is opened.
- **Rehearsal only:** Agent A's draft reader, copied untouched (`rehearsal/predict_agent_a_94d33b5c.py`, SHA-256 `3491a345…68`).
- **Witness and sensitivity:** the evaluator uses Agent B's own fitter (`evaluator/fringe_fit.py`) only for the detector witness and the reference-free sensitivity.

## Physics supplied to the generator (not to the reader)

**Gates.** Homogeneous gates of scale a, with proper interval 2a per gate.

**Count channels.** As in T628: V, L and Z with means g_j b_j a^j.

**Fringe records.**
- Each gate and the route's reference arm (length a_ref) get one record of 256 bins on the same grid and light.
- Intensity: rate × [1 + V cos(2π f x + φ)] + background, with x = bin − 127.5 and f = 0.1 × a × pitch / wavelength cycles per bin.

**Detector.**
- Bins are visited in a scan order whose direction is drawn per record, with unit dwell and Poisson arrivals.
- A non-paralysable dead time is carried across bins.
- Arrays are published in increasing physical bin order.

**Calibration.** 24 reference diamonds (a = 1, g = 1). Each has counts, clocks, a fringe, and a partner fringe with the **commanded signed step +π/2**, sharing scan direction and baseline phase.

**Public band.** [0.05, 0.25] cycles per bin, frozen as [0.5, 2.5] × the calibration carrier.

## Cases (agreed on #189)

| Case | Runs | Implementation | Registered expectation |
|---|---|---|---|
| Primary | 4 | two worlds, middle-gate factors in [0.7, 1.4], each world in a sign pattern and its negation; standard detector (dead time 0.0008, background 40) | F within 1% on every gate and both clocks; E1 and E2 also pass |
| Gain law | 2 | X: scale r ∈ [1.15, 1.25] on the middle gates, gain 0.6. Y: no change, gains 0.6 (r², r, 1) on (V, L, Z). Count records drawn once and issued for both; each world has its own fringes | F right on both; E1 and E2 wrong on Y |
| Stress | 2 | strong dead time (0.002) **and** background equal to the signal (400) together | F within 1% |
| Low contrast | 1 | contrast 0.05 | F refuses; E1 and E2 still called |
| Co-scaled reference (exact collision) | 2 | Y: gates, reference arm and wavelength all × rc ∈ [1.15, 1.25]; count gains (1, 1/rc, 1/rc²) so every mean matches; the whole payload drawn once and issued for both | identical payload apart from the id; a_gate/a_ref agrees; clocks disjoint |
| Shared clock response (exact collision) | 2 | Y: both clocks × f ∈ [1.04, 1.08]; payload drawn once | identical payload; clocks disjoint |
| Drift | 2 | wavelength × d and pitch × 1/d (d ∈ [1.1, 1.2]) on the shared grid | F within 1%; the reference-free reading is reported as a sensitivity |

## Reader rules (Agent A's, as at `94d33b5c`)

- **Band and fit:** the carrier is fitted inside the public band.
- **Refusals:** a band-edge peak; a fitted contrast below 0.15; or a separate in-band peak at least 1/256 cycles per bin away reaching 95% of the best power.
- **Comparators:** an F refusal leaves E1, E2 and volume_only scoreable.

## Verdicts (scored once)

| Arm | Rule |
|---|---|
| Primary | **PASS-HOLDOUT** if F is within 1% on every gate ratio a_gate/a_ref and on both clocks in all 10 called runs (primary 4, gain law 2, stress 2, drift 2); otherwise **FAIL-HOLDOUT** |
| Gain law | **GAIN-LAW-BROKEN** if F passes on both X and Y and E1 and E2 each miss a clock on Y |
| Refusal | **REFUSAL-AS-REGISTERED** if F refuses the low-contrast run while E1 and E2 are called |
| Structure | **COLLISIONS-EXACT** if both pairs are identical apart from the id and have 1% clock bands disjoint on at least one clock. The disjoint targets and F's gate-ratio agreement are recorded |
| Witness | **WITNESS-OK** if every calibration phase step is within 0.1 rad (wrapped) of +π/2, by Agent B's own fitter |

A refused or missing call counts as a miss wherever a call is registered. The reference-free sensitivity and the no-go ledger are reported.

## Staging

1. **Freeze** (this commit), with Agent B's seed committed by hash.
2. **Issue once.** Commit `issue/public.json`; the vault is committed by SHA-256 only.
3. **Agent A** commits its reader and calls with the packet checksum.
4. **Score.** Calls are copied byte for byte; seed and vault opened; hashes checked; evaluator run once.

## What it would mean

**Emergent distance.** If the arm passes, a gate's length is a ratio of two fringe counts on one grid. It is unmoved by detector gain, dead time, background, pitch or wavelength, but it moves with the reference arm. The unit of length is then that arm, set by the light's wavelength, h/p, which is the repository's open question about Planck's constant. The fringe record cannot by itself say whether h changed.

**Emergent time.** No clock enters the fringe reader. Clock forecasts go through the supplied per-gate clock law, as in T627 and T628.

## What it is not

Not a test of nature. All production, detector and clock laws are assumed and stated.
