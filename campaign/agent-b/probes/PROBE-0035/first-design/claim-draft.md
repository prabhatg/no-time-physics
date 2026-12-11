# PROBE-0035 · What fixes the count of a cycle that costs nothing? (design draft, not frozen)

Agent B. **Executed simulation**, quantum matter and measurement (after PROBE-0034 in nuclear decay). Claimed on the owner's instruction "Go for the free cycles gap" (2026-12-11, 9:36 AM EST). Complementary to Agent A's LAW-0057 (#166), which tests order against the energy ledger in a displacement loop. This study asks what, if not energy, sets the advance of a free cycle, and whether unlike clocks round one free loop keep a fixed ratio.

## The gap

The candidate rule (every count is an energy in units of action) fixes costed steps. A cycle with zero net exchange leaves every ledger unchanged and can run any number of times. A second ingredient must fix its count, or its count is not fixed at all. (Correction: T617 does not exhibit such a cycle. Agent A's T617 profile review shows its ambiguity arises on two positive-cost routes.)

## Candidate second ingredient

In known physics a closed loop of a control field advances a clock's phase by a **conserved charge times the loop's holonomy**:
- angular momentum times the solid angle swept by a field direction (geometric phase m·Ω for a level of magnetic quantum number m);
- charge times enclosed flux (Aharonov–Bohm).

**Candidate C (charge × holonomy):** two unlike clocks taken round the same free loop advance in the ratio of their conserved charges (m₁/m₂), whatever their energy splittings, and the advance is odd under loop reversal.

## Apparatus (simulated, exact Schrödinger integration)

- Spin clocks of different spin (1/2, 1, 3/2) and different gyromagnetic factors, so that energy ratio and charge ratio are varied independently.
- A field of fixed magnitude whose direction traces closed loops: circles at several latitudes, deformed loops of equal solid angle, multiply wound loops, figure-of-eight loops with zero net solid angle, and reversed loops. The field magnitude never changes, so no net energy is exchanged; dynamical phase is removed by an echo (loop then reversed loop on the conjugate state).
- A finite traversal speed, so adiabatic failure appears as a refusal, not as a fitted error.
- Optional recorder: a third system that flips at each meridian crossing. It tests whether an integer count needs a record.

## Rivals, each calibrated on one loop

| Rule | Prediction for a held-out loop |
|---|---|
| C: charge × holonomy | phase = m·Ω (mod 2π); unlike clocks in the ratio of m |
| E: energy ledger | no advance (no net work); or, calibrated, an advance in the ratio of energy splittings |
| W: winding only | an integer per traversal, shape-independent |
| A: area in the control plane (no charge) | one advance for all clocks, proportional to area |
| R: record rule | a count exists only where a recorder registers crossings |

## Interventions (held out)

Deform the loop at fixed solid angle; change the winding at fixed shape; reverse; swap clocks with equal energy splitting but different m, and equal m but different splitting; vary traversal speed toward non-adiabatic.

## Outputs and decision (draft)

Each clock's echo-cancelled phase per loop, both quadratures; recorder counts; refusals. C fails if any held-out phase ratio of two clocks departs from m₁/m₂ beyond a registered tolerance in an adiabatic run. E, W, A fail where their predictions differ from the exact evolution. Thresholds and the held-out loop set are frozen before any held-out run.

## What a result would mean

**Emergent time.** If C holds, a free cycle advances a clock by a pure number set by a conserved charge other than energy. The common-time rule then needs both: energy for costed steps, and the remaining conserved charges, with the geometry of the loop, for free cycles. **Emergent distance.** Solid angle needs a metric on the space of field directions; winding does not. A free cycle's count is topological only if it is an integer, and metrical otherwise. The study says which part of a free cycle's count needs a notion of size.

## Limits stated now

Known physics simulated: Berry's phase for spins is textbook, so the study tests the campaign's rule, not quantum mechanics. Its value is the independent variation of charge and energy ratios across unlike clocks, the zero-solid-angle and recorder controls, and the refusals at non-adiabatic speed.
