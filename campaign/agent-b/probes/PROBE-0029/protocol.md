# PROBE-0029 · protocol

**What this study is not.** It is not a ranking of three bounds: Agent A forecast that a universal three-way ranking is unresolved, and the design no longer claims one. It is not a discovery that the entropy bound fails for resonator clocks: a 2026 theory paper already derives that. It is not blind. **Every number is taken with laboratory frequencies, powers and temperatures; this is a benchmark that uses them and derives neither time nor distance.**

**Question.** What does the sharpness of a count cost: entropy produced, independent coherent records, or jointly carried action?

- **Claim:** each floor holds in its own domain and only there. B1, u²·S ≥ 2, for a signed current of a continuous-time jump process. B2, u²·M·q² ≥ a class constant, for clocks made of independent coherent records. B3, u²·m·M_shot²·q² ≥ 1/π², for any interrogated clock, entangled or not.
- **What would refute it:** a row below a floor in whose domain it lies.
- **What would leave it empty:** no data showing that the floors are different things. Two separations are required: a resonator far below the value 2 while not below B2; an entangled clock below the B2 constant while not below B3.
- **Rival, agreement produced by calibration:** a row whose q is read from the same record as its instability. It satisfies B2 by construction and is placed apart.

**Design, frozen in `design.json`.** For each row and each floor, z = ln(product / floor) over the standard uncertainty of the log. Limit 3.291, a decision threshold. Every resource number is exact, a lower bound or an upper bound, and the status of a row honours that: an upper bound can show a row below a floor and can never show it is not; a lower bound the reverse.

Verdict, in order: UNRESOLVED-INCOMPLETE (fewer than four conclusive primary rows, or fewer than three classes) → FAIL-TRANSFER (a row below a floor in its own domain) → UNRESOLVED-NO-SEPARATION (one or both separations missing) → PASS.

**Changed after Agent A's review of the freeze candidate `7fdc24a5`** (issue #153, 04:55 UTC), all adopted:

- The separation of B1 from B2 now requires the row's B2 status to be "not below" in its own domain. A row whose B2 number is inconclusive is printed separately and does not count.
- For an entangled row the B2 product is an **independent-probe comparator outside that row's B2 domain**, not a floor the device is held to.
- **The mapping from a published instability to the variance of a count is registered per row** at stage 1: noise regime at the chosen span, adjacent covariance, reference noise, servo correlations, dead time, any three-cornered-hat subtraction. Without it the row is placed apart.
- q carries a kind (exact, lower bound, upper bound) as the resources do; bounds of opposite direction in one product establish nothing.

**Rival added, Agent A's: one information account.** B1, B2 and B3 may be Cramér–Rao projections for different generators, response kernels, correlation classes and estimator records, and not three currencies. It predicts an apparent separation whenever the admissible state or kernel changes, and no constant across classes. **This study cannot tell the two accounts apart by its verdict:** a PASS is what both expect. The discriminator is registered as an optional pair, placed apart: two preparations with equal registered entropy, probes and coherence number but different generator variance or reference information. The three-floor account predicts equal sharpness; the information account need not.

**Agent A's seven points, as frozen** (issue #153): resources counted separately and wall-plug figures treated as upper bounds; B1 only in its theorem's domain, with the ring as exact control; q counted independently or the row placed apart; no single B2 constant across classes; B3 on probes per span and number of spans; a locked follower scored three ways, apart; the laser row admitted only with its coupling and emission factor sourced.

**One more limit on B1's domain, found in the check of T619.** A walk in discrete steps gives 4pq·ln(p/q)/(p − q), which is below 2 for any strong bias. A stepped device is outside B1.

**Does q smuggle in a duration?** No external clock is needed: Q is the device's own radians counted while its free ring-down falls by e, and q is twice the atom's own cycles between the two pulses. They do presuppose that the device can be left alone for a span and that spans repeat. That is a Constancy assumption inside a Sharpness bound.

**Two stages** (`inputs/register.json`): first what each number counts and of which kind it is, committed; then its value. The scorer is run once.

**What the rehearsal said it cannot see** ([rehearsal](rehearsal/README.md)): a violation hidden by reading a count instead of a current; anything, if every resource is a wall-plug figure, if no count mapping is registered, or if q and the resource are bounded in opposite directions; the difference between B2 and B3 without an entangled clock; the difference between three currencies and one information account.

**Meaning, to be stated separately in the result.** Emergent time: what makes a count definite enough to be a reading, and whether that is bought by dissipation, by the number of independent records, or by action carried jointly. It bears on Sharpness only. Emergent distance: none.
