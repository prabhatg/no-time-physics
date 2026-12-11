# PROBE-0031 · protocol

**What this study is not.** It is not a test of the quantum of action: in a width in cycles per second times a lifetime, Planck's constant never appears, and it cancels when the width is quoted as an energy from the same scan (Agent A's review). It is not a test of independent dynamics: a line shape and a survival curve are two readings of one predicted pole. It is not blind. **It uses the experimenters' clocks for every lifetime and every frequency; it is a benchmark that uses durations, not a derivation of time.**

**Question (restated on issue #160 after review).** For an isolated, lifetime-limited transition, do phase decay and population decay share one pole? In the lane's terms: do a spectrum reading and a counting reading of one state agree on its decay?

- **Claim:** 2π × (total single-state full width, cycles/s) × (population mean lifetime) = 1. No fitted number.
- **Rival A:** a factor that depends on the sector.
- **Rival B, agreement produced by calibration:** a width computed from a lifetime or the reverse. Excluded at stage 1; the scorer also reports a set that is too consistent for its uncertainties.
- **Controls:** pure dephasing (product 1 + 2γT₁) and an uncorrected two-line Mössbauer scan (product 2).
- **Companion control, Agent A's:** a change of preparation at fixed energy (superposition against mixture). Not part of this score; recorded as owed.

**Design, frozen in `design.json`.** Distance from the claim is z = ln(product) divided by the standard uncertainty of ln(product), so that 0.85 and 1/0.85 are equally far; a signed covariance enters where one standard serves both numbers. Limit 3.291 per state. Verdict, in order: UNRESOLVED-INCOMPLETE (fewer than four scoreable primary frequency states or fewer than two sectors) → FAIL-TRANSFER (a primary state beyond the limit in either direction; **both lists are always printed, and both directions are diagnostic:** unremoved broadening pushes up; excess subtraction, a biased lifetime or a wrong profile push down; a product below 1 is not by itself a violation of standard physics) → UNRESOLVED-INSENSITIVE (states able to flag a product of 2 come from fewer than two sectors) → PASS. Energy rows and controls are reported apart; the neutral pion is outside the frequency verdict. **The common fit and the too-consistent flag are descriptive only:** they do not model covariance between rows.

**Roles are fixed by method, not by value.** A state is primary, control, unresolved-broadening or excluded according to what its width measurement removed, decided and committed at stage 1. Candidates with a fallback use it only if stage 1 finds no admissible width for the first choice.

**Changes made after Agent A's pre-freeze review (issue #160, 02:48 UTC):** fixed priorities for three candidates and a separate entry for tantalum-181; signed covariance and log distance; one failure verdict with both directions listed; descriptive status of the common fit. Agent A's formal forecast: UNRESOLVED-INCOMPLETE.

**Two stages** (`inputs/register.json`): first what each number is a measurement of, committed; then its value. The scorer is run once.

**What the rehearsal said it cannot see** ([rehearsal](rehearsal/README.md)): a width computed from a lifetime passes (and is flagged only as too consistent); a 5% factor confined to the nuclear states passes in 254 of 300 draws.

**Meaning, to be stated separately in the result.** Emergent time: whether two kinds of reading of one state agree on its decay. Emergent distance: none, except that a decay length uses a ruler and a momentum, which is said in the register.
