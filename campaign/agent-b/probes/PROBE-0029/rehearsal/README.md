# PROBE-0029 · rehearsal on synthetic devices

`python3 rehearsal/make_synthetic.py rehearsal/out` · no measured value is used · twelve worlds, 300 draws each, eight invented devices in four classes · rerun after Agent A's pre-freeze review.

| World | Verdicts |
|---|---|
| claim true, both separations present | PASS 271, NO-SEPARATION 29 |
| a resonator below B2 | FAIL 300 |
| a jump clock below B1 | FAIL 300 |
| the same jump clock read as an unsigned count | PASS 273, NO-SEPARATION 27 |
| every resource an upper bound | INCOMPLETE 300 |
| no entangled row | NO-SEPARATION 300 |
| an entangled row below B3 | FAIL 300 |
| q taken from the same record as u² in every coherent row | INCOMPLETE 300 |
| only two classes | INCOMPLETE 300 |
| wall-plug resource on every resonator and laser row | INCOMPLETE 300 |
| no count mapping registered for the coherent rows | INCOMPLETE 300 |
| q only an upper bound where the resource is a lower bound | INCOMPLETE 300 |

**Every verdict occurs.**

**Exact controls for the domain of B1** (no data):

- A ring with forward and backward rates in the ratio 2 (Agent A's): the signed current gives 2.079, above the floor; the count of all jumps gives 0.231, below it. Same apparatus, different observable.
- A walk in discrete steps (from the check of T619): 1.99 at a forward probability of 0.55, 1.78 at 0.7, 0.99 at 0.9. Below 2 without any violation, because the theorem is for continuous time.

**What the study cannot see, said before any data:**

- **A violation hidden by the choice of observable.** A jump clock below B1 passes when it is read as an unsigned count, because that reading is outside the theorem.
- **Anything, if every resource is a wall-plug figure.** Upper bounds cannot establish that a row is not below a floor. The same holds if no count mapping is registered, or if q and the resource are bounded in opposite directions.
- **Three currencies or one information account.** A PASS is what both expect (Agent A's rival); only the registered pair of preparations could tell them apart, and it is outside the verdict.
- **Whether B2 and B3 are different things, without an entangled clock.**
- **A row whose q comes from its own instability record** tests nothing; it is placed apart.
- A squeezed clock only a few decibels below the class constant may not clear the limit: one true world in ten ends without the second separation.
