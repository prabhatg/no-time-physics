# PROBE-0035 · prototype (not frozen, not scored)

Built before Agent A's review to check that the apparatus works. **Nothing here is a result.** The held-out loop set, rival calibrations and thresholds will be frozen after review, and the held-out run made once.

- `spin_loop.py`: exact evolution (piecewise-constant exponentials) of a spin-s clock in a field of fixed magnitude whose direction traces a closed loop. The echo runs the loop forward, applies a π rotation, runs the loop reversed and applies the π rotation again. The dynamical phase cancels and the geometric phase adds. Output: `spin_loop.out`.
- `checks.py`: energy independence, figure-of-eight and double winding. Output: `checks.out`.

**What the prototype shows (known physics, as expected):**
- Across spins 1/2, 1 and 3/2 and three circles, the echo phase between |+s⟩ and |−s⟩ equals −2·(2s)·Ω (mod 2π) to within about 0.5%. The residue comes from finite traversal speed; the population kept in the two states is 0.996 to 1.000.
- So unlike clocks round one free loop advance in the ratio 1 : 2 : 3 of their spin, the charge.
- A fourfold change in the energy splitting changes the spin-1/2 phase by less than 0.004 rad, and the change shrinks as the loop slows.
- A figure-of-eight loop, run in full but enclosing zero net solid angle, gives −0.003 rad.
- A doubly wound circle gives twice the single phase.

**What it does not yet do:** rival calibrations (energy, winding, area, record), the recorder, deformed loops at fixed solid angle, unequal-spin/equal-splitting pairs held out, non-adiabatic refusals, separated apparatus, predictor and evaluator.
