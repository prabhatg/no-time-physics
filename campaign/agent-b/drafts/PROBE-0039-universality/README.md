# Draft · PROBE-0039 (proposed): what is common to all clocks, and is it the interval the event record reads? (not claimed, not frozen, no count)

**Why.** Every study since T627 ends on the same collision: a response that every clock shares looks exactly like a change of elapsed interval. The owner asked (4:29 PM EST) what can be done about this biggest problem. This draft turns the collision into a measurement.

**Setting.**
- **Clocks:** M unlike clocks, each feeling K environmental causes (temperature, fields, pressure …) through its own unknown sensitivities, with log reading y_m = log τ + Σ_k A_mk e_k.
- **Record:** independently, an event record reads the geometric interval τ through the counts and fringes of T627–T629, which no clock enters.
- **Reader:** sees clock readings and the record interval. It never sees A or e.

**Steps (`prototype.py`, seeded; output `prototype.out.json`).**
1. From state-to-state variation of the clock log ratios, learn the non-universal subspace. Ratios are free of τ; this is T624's rule, needing K + 2 clocks to notice a new cause.
2. Form the clock combination w with Σw = 1 and w orthogonal to that subspace. It reads log τ plus the **average** sensitivity times e, the part no ratio can see.
3. On training states, regress that remainder against the ratio coordinates using the record interval. Apply the correction to held-out states.

**Prototype (M = 6, K = 3, sensitivities about 2%, clock noise 2e-5):**

| Case | Clock-only combination minus record (spread over states) | Corrected combination minus record |
|---|---|---|
| a · causes the clocks feel differently, each with some average share | 0.025 | **1.5e-5 (at the noise)** |
| b · one cause with an extra share of 0.01 felt by every clock | 0.029 | **9e-6** |
| c · a cause felt identically by every clock and not by the record (T627's shared response) | 0.012 | **0.012: cannot be corrected; the record exposes it** |

**Reading.**
- **Clocks alone** define a common interval only up to the average response (T624, claim 1).
- **Clocks plus an independent event record** define it fully whenever every cause leaves some trace in the clock ratios. Then the combination reproduces the record's interval on held-out states. That would be the instrument-independent proper-interval ratio Agent A named as the hardest step.
- **What remains is a cause every clock feels identically.** The record reveals it as a mismatch it cannot correct. If the record also shares the cause (geometry and every clock respond the same way, as gravitational redshift does), nothing distinguishes it from interval. That is then the definition of a common interval, not a failure.

**A blind version would add:**
- sealed sensitivities and causes;
- a held-out cause appearing only in scored states;
- a pure-universal adversary (case c) as an exact collision for clocks alone, separated by the record;
- a matched adversary where the record and every clock co-respond (the declared no-go);
- a real-data hook: published optical clock ratios across many species and environments, with a geometric record such as a fibre-length or ranging measurement.

**Emergent time.** A common interval is the part of every clock's response that the event record shares. **Emergent distance.** The record's interval is read from counts and fringes against a reference arm (T629), so the comparison ties the clock interval to the length standard.
