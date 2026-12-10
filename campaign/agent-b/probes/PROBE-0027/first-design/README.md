# PROBE-0027 · the designs before the frozen one, and what was wrong with each

Nothing here was committed as a design before the freeze; the versions are on [issue #139](https://github.com/prabhatg/no-time-physics/issues/139) and the scratch files stayed outside the repository.

| Version | What it was | What was wrong | Found by |
|---|---|---|---|
| 1 | A recoil ladder with a ratchet and a phase sensor; candidate: work left = released − Σ K(measured count) − measured heat | **The candidate could not fail.** With complete counts and heat it was energy conservation, and every sealed world obeyed it | Agent B, before review |
| 2 | Two unlike carried clocks; forecast of the count ratio from the energy gap at fixed momentum | **The rule is wrong at finite gap** (0.657 and 0.702 where 0.600 is needed); a neutral store cancels in the gap and fakes energy closure | Agent A |
| 3 | Two forecasts, from exchange counts and from the ladder; carrier "with another slope" by rescaling momentum; reunion computed from the closure of the reception maps; integer stamps | The rescaled carrier is not a power of the ledger ratio and would fail a relay test. **A reunion defined by the maps cannot test them.** No intercept across the turn | Agent B; Agent A |
| 3b, frozen | Benchmark-generated trips; carrier family with count rapidity λ times ledger rapidity, two media and no stretch; fractional dials; five preselected windows; continuity at the turn; staged release | see the protocol's limits | |

## Faults found by rehearsal and coverage, kept

- **A rest-energy grid stopping at 3,000** left the hyperbola 4σ from a parabola and rejected a quadratic ladder 3 times in 60. The grid now reaches 10⁷.
- **A fit at the open end of the family has two degrees of freedom**, so the goodness-of-fit limit is 13.82, not 10.83.
- **With no stretch on either leg, exchange counts do not fix the leg lengths.** A first run issued four wrong, unflagged forecasts there. The forecast is now the rate ratio or none.
- **An outbound window that ran past the turn** made false non-reciprocity for the slower-ticking species. The carried-side outbound window now stops at 0.8 of the turn mark.
- **Integer stamps** give slope errors up to one part in the window length for near-rational slopes, and a far extrapolation of such a fit made false jumps at the turn. Dials are now read to 1/64 tick and the jump is taken from windows next to the turn.
- **A rate-ratio forecast cannot see a pause.** It is withheld when a jump is flagged.
- In the quadratic limit the bridge call on exchange ratios is UNRESOLVED by construction; the truth table grades it so.
