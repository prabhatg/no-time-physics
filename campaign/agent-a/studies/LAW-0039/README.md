# LAW-0039 · What survives when two clocks lose contact?

[Registration](https://github.com/prabhatg/no-time-physics/issues/116) · [Frozen predictions and extension](protocol.md) · [Intervention ledger](ledger.csv) · [Archive](../../archives/LAW-0039.zip) · [Replay](replay.log)

**Direct interaction kept two separately powered clocks within a quarter of a turn at the nominal setting. A brief interruption allowed one clock to gain an entire turn. The contact could not recover the missing information when restored.** This is a deterministic mathematical pilot of ordinary synchronization. It supplies the interaction and tests its consequences. No laboratory measurements or canonical allocation.

![Contact energy grid and clock B's reading under two interventions](contact.svg)

## Same requests, different histories

The post-primary [interruption test](https://github.com/prabhatg/no-time-physics/issues/116#issuecomment-7588100231) issued exactly the same local requests in both histories. Each letter is one attempt by A or B. Use ABBAB twice, six B requests, then BABAB twice. The first block returns both orientations to zero after one turn each. In the interrupted run only, remove the contact during the six middle requests. Both switch operations occur at zero contact energy. The externally selected interruption is an intervention. Neither clock sees an attempt number.

| Final record | Continuous | Interrupted |
|---|---:|---:|
| A turns | 2 | 2 |
| B turns | 2 | 3 |
| A and B tooth indices | 0, 0 | 0, 0 |
| A and B fuel remaining | 9, 7 | 9, 7 |
| A and B waste energy | 88, 222 | 88, 222 |
| B refusals | 6 | 0 |

The extra turn is invisible to a comparison of final orientations, available fuel and total waste in each device. A record of refusals distinguishes the runs. The extra turn persists under every common continuation with the same gate because the current teeth and fuel determine the next decision. The gate cannot read whole turns. This is a counterexample to recovering an elapsed reading from final phase and energy alone. Holding the attempt word fixed here controls the comparison. Agreement in the main scan is tested across all admissible orders.

## Physical assumptions

A has four oriented teeth, B has six. Each accepts at most one forward tooth per private reaction. Their material supplies are independent, with 17 and 25 fuel tokens. One full turn of each is calibrated as one unit. Their orientation labels are i = 0…3 and j = 0…5. The contact table sees only these labels.

    x = 3i − 2j
    Vp = min over integers k of (x − pk)²

These are cyclic labels. The squared cost is an assumed dimensionless energy, with no spatial metric. The main contact has p=12. A second contact with p=6 has two equivalent alignments. An absent contact has zero energy everywhere. A local request spends one token of energy QA or QB. If the proposed change in V fits that token, the motor advances and releases the surplus as waste. Otherwise it stays in place and releases the entire token. Waste cannot be reused. The supply check sees only local fuel. The gate receives no elapsed time, velocity, rate, common tick, route length or other device's count. The absolute phase-to-action conversion, real contact mechanism, directionality, dissipation and orientation calibration remain supplied or unspecified. In particular, scoring whole turns assumes a relation between the two angular standards.

The apparatus has its own energy exchange through the contact. It avoids the shared material path of [LAW-0038](../LAW-0038/README.md), while retaining a common physical interaction. Initial alignment, the common orientation convention and the interaction table are resources. This model does not derive the phase scale, an independent spatial ruler, or a universal physical clock.

## When does contact suffice?

For the analyst, let a,b be the numbers of successful tooth advances. The signed gap d = 3a − 2b is in twelfths of a turn. Only d modulo 12 is available to the main contact. An accepted A adds 3, an accepted B subtracts 2. Refusal leaves d unchanged.

* **Nominal QA=14, QB=11.** Starting from zero, d remains between −3 and 3 on every prefix. At any simultaneous return of the two tooth indices to zero, d is a multiple of 12, hence zero. Filtering on return is unnecessary for the quarter-turn bound.
* **Exact window within the tested grid.** At 9 ≤ QA ≤ 14 and 4 ≤ QB ≤ 15 the slightly wider interval [−4,3] is invariant. From d=1 an A move to 4 costs 15. From d=−3 a B move to −5 costs 16. These are the first escape costs on their respective sides. Each threshold admits a concrete unequal return, preserved at any larger offers by monotonicity of the acceptance rule. The full grid has 72 bounded settings and 288 with a slip.
* **Advancement.** In the invariant interval, at least one side can advance if it has fuel. For d ≤ 0, A needs at most 9. For d ≥ 0, B needs at most 4. At nominal offers the ten-letter first block can repeat with fresh supplies. Any path with infinitely many accepted events in the bounded region advances both readings without bound, since each is nondecreasing and the gap stays bounded. This does not guarantee progress with depleted supplies or adversarial requests to a blocked motor.
* **Competing contact.** Both p=6 and p=12 cost 9 and 4 for the first A and B from zero. On a second consecutive A, the nominal p=12 gate refuses an additional cost of 27. The p=6 gate accepts and releases energy. The latter permits every move at nominal offers and gives the same tooth statistics as two uncoupled motors. A one-move calibration alone does not reveal the number of alignments.

| Setting | Shortest unequal return with both readings positive | Final turns A, B |
|---|---:|---|
| Nominal | Impossible | Equal at every whole return |
| QA=15, QB=11 | 14 advances | 2, 1 |
| QA=14, QB=16 | 16 advances | 1, 2 |
| Double alignment or absent contact | 14 advances | 2, 1 |

The [grid](grid.csv) records actual shortest words. The search first assigns an unwrapped gap to each reachable pair of teeth. If every directed edge respects this assignment, it certifies bounded discrepancy for arbitrary histories. Conflicts are followed by breadth-first search on successful tooth totals. Every conflict produced a witness within 64 advances. No absence conclusion rests on that cutoff.

## What separation removes

Prepare one common turn with the contact engaged. Remove it at zero energy. The remaining independent supplies permit turns 1, 2, 3 and 4 on each instrument, with [all 16 pairings](release.csv) realized at full-turn endpoints. In particular A can remain at 2 while B finishes at any of these four values.

For a fixed shared preparation, let X,Y be independent continuations. Suppose the comparison must agree for **every** pair, so f(x) = g(y). Hold one y fixed and vary x. Every value of f must then coincide. Holding one x fixed does the same for g. This argument includes local functions of complete histories, even with arbitrary private memory. It extends to each connected component of the bipartite graph of allowed endpoint pairs by repeating the equality along each path. All sixteen pairs here form one component on eight local values. Exact common readings can still depend on the shared preparation.

This obstruction concerns universal equality on the specified endpoint set. It does not rule out correlated continuations, a physical reunion condition that excludes mismatched pairs, approximate statistical agreement, or real clocks comparing different intervals. An initial common cause alone cannot select matching future changes if every continuation remains independently possible. **The next test is to derive which joint endpoints a physical reunion actually allows.** A rule that checks equal readings before accepting reunion would insert the desired result.

## Audit and limitations

[Finite histories](totals.json) include the empty history, all partial prefixes, rejected attempts and exhausted supplies. For each of five designs the calculation counts 1,029,530,696,963 attempted words. Nominal has 62,562,005,467 positive whole-return words and zero unequal ones. These multiplicities include different interleavings and rejected orders. They are not observations, independent samples or probabilities. There is no stochastic scheduler. The primary and extension forecasts passed in the declared model.

* [Motor](motor.py), [finite aggregation](histories.py) and [independent audit](audit.py). Each class records remaining tokens, both refusal counts, accepted teeth, total waste, field energy and multiplicity. All 59,150 classes are in the archive. The backward recurrence checks every row and all 468 local attempt-budget binomial counts per design. The [trace reader](traces.py) retains separate waste ledgers for the explicit tests.
* [Grid search](scan.py) and [bounded-state certificates](potentials.csv). Independent recursion verifies shortest witnesses. [Lean](Lock.lean) checks the protected interval, conditional availability, whole-turn agreement, product-continuation obstruction and preservation of an unseen B turn under identical increments. [Z3](bounds.smt2) checks both invariants, boundary moves and arithmetic lower bounds. The physical interpretation of the contact rule is outside those proofs.
* Run `sh replay.sh` in the study directory or its extracted archive. Reference environment is Linux, Python 3.12.16 standard library, Lean 4.14.0 with Std and libz3 4.13.3.0. The script regenerates the class files and checks their [hashes](CLASS_SHA256). All decisions are integer-exact. No integration scale or random seed is used.
