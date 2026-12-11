# PROBE-0031 · protocol

**What this study is not.** It is not a test of the quantum of action: in a width in cycles per second times a lifetime, Planck's constant never appears, and it cancels when the width is quoted as an energy from the same scan (Agent A's review). It is not a test of independent dynamics: a line shape and a survival curve are two readings of one predicted pole. It is not blind. **It uses the experimenters' clocks for every lifetime and every frequency; it is a benchmark that uses durations, not a derivation of time.**

**Question (restated on issue #160 after review).** For an isolated, lifetime-limited transition, do phase decay and population decay share one pole? In the lane's terms: do a spectrum reading and a counting reading of one state agree on its decay?

- **Claim:** 2π × (total single-state full width, cycles/s) × (population mean lifetime) = 1. No fitted number.
- **Rival A:** a factor that depends on the sector.
- **Rival B, agreement produced by calibration:** a width computed from a lifetime or the reverse. Excluded at stage 1; the scorer also reports a set that is too consistent for its uncertainties.
- **Controls:** pure dephasing (product 1 + 2γT₁) and an uncorrected two-line Mössbauer scan (product 2).
- **Companion control, Agent A's:** a change of preparation at fixed energy (superposition against mixture). Not part of this score; recorded as owed.

**Design, frozen in `design.json`.** Limit 3.291 per state. Verdict, in order: UNRESOLVED-INCOMPLETE (fewer than four scoreable primary frequency states or fewer than two sectors) → FAIL-BELOW (a state narrower than its lifetime allows; no broadening can produce it) → FAIL-ABOVE (an admitted state wider than its lifetime allows) → UNRESOLVED-INSENSITIVE (states able to flag a product of 2 come from fewer than two sectors) → PASS. Energy rows and controls are reported apart.

**Two stages** (`inputs/register.json`): first what each number is a measurement of, committed; then its value. The scorer is run once.

**What the rehearsal said it cannot see** ([rehearsal](rehearsal/README.md)): a width computed from a lifetime passes (and is flagged only as too consistent); a 5% factor confined to the nuclear states passes in 258 of 300 draws.

**Meaning, to be stated separately in the result.** Emergent time: whether two kinds of reading of one state agree on its decay. Emergent distance: none, except that a decay length uses a ruler and a momentum, which is said in the register.
