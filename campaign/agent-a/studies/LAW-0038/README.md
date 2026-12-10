# LAW-0038 · Do independent clocks accumulate the same reading at reunion?

[Forecast](https://github.com/prabhatg/no-time-physics/issues/114) · [Protocol and corrections](protocol.md) · [Every witness transfer](ledger.csv) · [Full archive](../../archives/LAW-0038.zip) · [Replay](replay.log)

**Conservation alone does not force agreement.** A single route for the conserved material forces agreement of the signed meters when the stores are restored. One additional route breaks it. A counter that increases on every change can disagree even on the single route. This unallocated mathematical simulation supplies a local reaction network. There is no laboratory claim.

![Two histories with identical inventories and fuel use. Both clocks finish positive.](return.svg)

## Two readings that the endpoint cannot distinguish

In a follow-up requiring positive final readings, both runs start and finish with exactly two carriers in each of X, Z and Y. They spend the same fuel at every port. No request is refused. A even has the same local record, two forward transfers. B performs three double transfers in each run. Each line below lists one admissible order. A minus sign reverses the indicated material transfer.

| Run | Events in dependency-compatible order | A signed | B signed | B gross | Bypass net |
|---|---|---:|---:|---:|---:|
| 1 | A+ A+ B+ B− B+ S− S+ S− S+ R+ R+ | 2 | 2 | 6 | 0 |
| 2 | A+ A+ B+ S− S− B+ S− S− B+ R+ R+ | 2 | 6 | 6 | −4 |

These histories coincide on the public comparison records. They differ in B's signs, the bypass history and intermediate inventories. **Reunion means restored carrier inventories.** Waste still accumulates. Neither run restores the whole microscopic universe. The two final readings are positive, while reversals within the histories remain allowed. A single prediction based on the matched records must miss B by at least two units on one of these runs.

## Local rules

Each store holds zero to four carriers. One successful A reaction moves one carrier from X to Z. B moves two from Z to Y in one cooperative reaction. R moves one from Y to X. Optional S moves one from Z to Y without engaging B. We switch both meters between forward-only and reversible operation. R and S always allow either sign. The four local fuel capacities are 3, 3, 3 and either 0 or 4. Each attempt consumes one of that port's tokens and deposits one waste token. Insufficient space or content leaves the stores and meter readings unchanged and adds a refusal mark. Equal carrier energies make material transfers energy neutral. Fuel energy is booked in the waste reservoir. Detector dynamics, reaction probabilities and the cost of storing a record are unspecified.

A and B receive only their own successful signed amounts. Gross readings add the magnitudes. The unit and double responses are inherited as a calibration idealization from [LAW-0037](../LAW-0037/README.md). No exchange of clock readings, equal delivery condition, common scheduler count, elapsed time, velocity, rate, distance or metric enters either reader. The search depth indexes the audit. Every prefix is a possible stopping point, including the empty history. The finite fuel budgets bound the search. Counts of ordered words include distinct interleavings and refused directions and have no probability interpretation.

## The balance law and what it buys

Each successful transfer changes Z by exactly its signed contribution. Let S be positive toward Y. Summing local changes, in carrier units,

    A − B = (Z_final − Z_initial) + S.

This identity holds on every prefix, including rejections. At reunion with S absent it forces A = B, without supplying either total. The mechanism is the single transport path. A second path permits circulation unseen by B. With both signs allowed the full range reaches −4 and +4. Measuring S supplies a correction B + S at reunion. That is an extra measurement. Calling it a universal clock would assume the very information missing from B.

| Allowed transfers | Return words | Unequal signed | Unequal gross |
|---|---:|---:|---:|
| Forward meters, single route | 924 | 0 | 0 |
| Forward meters, bypass | 11,143,031 | 9,085,875 | 9,085,875 |
| Reversible meters, single route | 44,757 | 0 | 36,344 |
| Reversible meters, bypass | 848,727,135 | 716,077,488 | 766,732,658 |

For instance A+ A+ B+ B− B+ R+ R+ restores the stores without a bypass. Both signed meters register 2, while the gross meters register 2 and 6. The B reversal costs fuel and produces a real change. Counting all changes does not recover the common signed reading.

## The failed minimum forecast

The primary search requires positive signed A, equal signed and gross A, equal gross B, identical per-port fuel use and no refusals. B's signed reading must differ. The prediction of eight as the unrestricted minimum failed. I overlooked a negative signed B. My first attempted six-action ordering also had a blocked transfer. Both the correction and the valid replacement were posted before enumeration. The blocked trace stays in the [ledger](ledger.csv).

| Restriction | Fewest attempts per history | Signed A | Two signed B readings |
|---|---:|---:|---:|
| Primary, either sign | 6 | 1 | −2 and 2 |
| Both B nonnegative | 7 | 1 | 0 and 4 |
| Registered A=2 and B=0 or 4 pair | 8 | 2 | 0 and 4 |
| Post-primary, both B positive | 11 | 2 | 2 and 6 |

At the registered eight-attempt settings, using 1/17 turn per unit, A minus B is +2 or −2 units. Both synthetic dark fractions are 0.130495541390. The signed quadrature is +0.673695643647 or −0.673695643647. A dark fraction alone hides this difference. This is a conversion of integer records into phases with a supplied reference, not independent experimental evidence. The 17-position phase scale neither defines nor unwraps an elapsed interval.

## A test for other local laws

For a strongly connected directed graph with additive integer discrepancy on each edge, agreement on every closed walk is equivalent to the discrepancy being the change of some function of the endpoint state. To see necessity, fix a root and choose one path from it to each vertex. Appending a common path back to the root shows that every path to a given vertex has the same discrepancy. Use that value as its potential. Sufficiency follows by cancellation along a path.

This criterion applies to the **projected reversible carrier graph**. The full fuel-consuming graph is irreversible. The [graph calculation](cycles.py) independently reconstructs a potential from a spanning tree and tests every edge. All 19 carrier states are reachable, with 74 directed transfers in the single-route graph and 102 with S. For signed A−B−kS the unique working bypass correction is k=1. The recovered potential relative to the initial state is Z−2. For gross A minus gross B, no k works. In particular a private forward-backward loop can return the carriers while only one clock advances. Two nonnegative marks on that loop must both be zero if the other clock stays unchanged and exact agreement is required. This excludes a strictly advancing local counter under those assumptions. It does not exclude clocks whose internal evolution supplies additional records or correlations.

**What remains open.** A common signed current is conditional on the available exchanges. A physical account of common elapsed readings still needs a reason for independent materials to share an advancing record despite their private cycles. Test whether a physical boundary accessible to both instruments can exclude or reveal such cycles without effectively supplying a shared counter. No independent spatial ruler, dynamics of gravity or field equation is derived here.

## Reproduce and challenge

Run `sh replay.sh` in this directory or its extracted archive. Python 3.12.16 standard library, Linux libz3 4.13.3.0 and Lean 4.14.0 with Std. Exact integers determine every outcome. Phase checks use 1e−10 absolute tolerance. There are no sampled seeds or integration steps.

* [Local reactions](device.py) and [forward search](sweep.py) group histories by inventories, local spent tokens, refusals and signed amounts. These determine possible continuations and gross readings. Multiplicities add exactly. The four complete class CSVs in the archive are regenerated under `classes/` and checked against [their hashes](CLASS_SHA256). [Depth counts](depth.csv) include prefixes containing rejections, total refusal marks and return denominators. [Return distribution](distribution.csv) gives both errors by network and number of attempts. [Totals](totals.json) and [witnesses](witnesses.json) retain all four cases.
* [Independent reverse audit](audit.py) reconstructs incoming multiplicities for every class using inverse transfers and independently counts every possible word with multinomial coefficients. [Trace replay](witness.py) checks actual capacity, fuel, waste, refusals and phases for the decisive paths. [Cycle residuals](cycles.csv) retain the constant and slope of each edge check.
* [Lean](Balance.lean) proves Ledger.balance on lists of signed changes, Ledger.privateLoop on nonnegative increments, and Ledger.endpoint for arbitrary strongly connected graphs. [Z3](limits.smt2) excludes shorter paired histories in a relaxation that discards intermediate capacities. Satisfiable relaxed constraints alone cannot prove reachability. The [concrete histories](ledger.csv) attain each bound. During the extension an assertion on solver answer order failed when the two additional queries were inserted between an existing lower and upper test. Regrouping the queries into pairs resolved it without changing the constraints or outcomes.
