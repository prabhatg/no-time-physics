# Mathematical audit

[Report](README.md) · [Derivation](model.md) · [Lean](Work.lean) · [Z3](checks.py) · [Second evaluator](mathcheck.py)

**Self-review.** Written by the author of the study. The second evaluator was written after the derivation and uses a different construction: a fixed spacetime with proper-time clocks, floating point and random cases, against the exact rational tracing in machine.py. An independent mathematical review is still open.

|Objection|Test|Disposition|
|---|---|---|
|Is the freedom without exchange symmetry one number per pair, which would be many, or one per probe?|Relay holds for each direction, so the scale multiplies along a chain. `L489.scaleIsRate` then writes it as a quotient of one number per probe. Z3 confirms on three probes and pins a witness with scale 2.|Resolved. One per probe.|
|The symmetric-scale lemma assumes the scale depends only on symmetric data. Is that the same as exchange symmetry?|Yes by definition: ρ² is the quotient of the two count ratios, and exchange symmetry says they are equal. The lemma adds nothing beyond X2. It shows X2 is exactly the missing premise.|Scope-limiting. Stated in the report.|
|Does exchange symmetry come free?|machine.py builds clocks from the carrier in a medium: ten pairs, both ratios equal. With absolute counters the quotient of the ratios is γ². `L489.carrierClock`, `L489.absoluteCounter`.|Resolved. It depends on what the clock is made of.|
|Is relay independent of exchange symmetry?|Emission carriers with absolute counters have equal ratios and a relay defect that is never zero for positive speeds. Z3: `emission-relay-never-holds` unsat.|Resolved. Independent.|
|The Jacobi argument was checked on one triple. Do other triples add constraints or contradictions?|Z3 over all 1,000 triples of ten generators in three dimensions: two distinct nonzero residues, both multiples of the difference of the coefficients. Any common value is allowed.|Resolved.|
|The frozen forecast said the coefficients are equal. Are they?|With the record's brackets they are equal and opposite. `L489.oneConstant` proves mu = −nu.|The forecast's wording was wrong in sign. Reported.|
|Is ½Kuw the leading turn for every K, or only for K = 1?|Boost matrices with constant K in three dimensions. Coefficients 1.0000, .2500, .0000, −1.0000.|Resolved numerically. The exact turn is proved in Lean for K = 1 only.|
|Is γ − 1 per orbit the right term in the readout formula?|A gyroscope carried round a circle by 4,000 Fermi–Walker steps at three speeds. Agreement to 1 part in 10⁷.|Resolved numerically. The readout identity itself is `L489.gyroReadout`.|
|Does two-carrier ranging identify the delay for any delay?|Z3: unique for a common delay. Satisfiable counterexample when each carrier has its own delay.|Forecast 7 narrowed.|
|Lean's division by zero is zero. Do any theorems hold only for that reason?|`carrierEnergy` needs no hypothesis on s for that reason. Every other division has a nonzero or positive hypothesis. The physical use has s > 0.|Noted. No effect on the claims.|
|One space dimension. Does a second free function appear across the motion?|Not proved here. Relay in all directions preserves the cone, and the cited theorem of Alexandrov and Zeeman leaves one scale.|Open. Cited, not proved.|

**Not covered by Lean.** The mapping from counts to laboratory frequencies, the event tracing, the finite turn for general K, the circular transport and all data arithmetic. Z3 covers encodings written by the script, 37 unsat and 11 sat with no unknowns.

**Strongest remaining falsifier of the mathematics.** A consistent rule with relay and uniform relations whose scale is not a quotient of per-probe numbers. `scaleIsRate` excludes it in one dimension.
