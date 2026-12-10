# What the intermediate contact identifies

The [Lean proof](Contact.lean) and [Z3 queries](buffer.smt2) treat only the Y channel. They use integer ticks and energy units. A supplied 60,000 units per leg at 20 units per advance gives 3,000 nominal advances per leg. After a contact, let m, r and h be the cumulative tick equivalents retained in the material, retained by the reader and converted to inaccessible heat. A return from storage reduces the current retained count. For an additive turn bias b in ticks and meter zero e in energy units, the two readings are

$$D=m+r+h+b,\qquad K=20(m+I r)+e.$$

Here D is nominal minus reported advances. I is 1 for a meter that includes reader storage and 0 for one that excludes it. Both boundaries exclude heat. A single specimen shares e across contacts. Distinct hypotheses can use different allowed zeros unless a common calibration fixes them. These are conditions on local records. The proof assumes the allocation and readout laws, with no dynamics of transfer, clock synchronization, sampling or thermal relaxation.

## Lean theorems in namespace Contact

| Statement | What follows |
|---|---|
| `budget` | Subtracting the three cumulative amounts from the nominal number of advances leaves a nonnegative count when their sum fits the budget. The four energy terms sum to the supplied charge. |
| `endpoint`, `matchedEndpoint` | Every permanent material split p + q = 30 ends at deficit 30 with 600 units stored. In particular 15 + 15 and 0 + 30 match. |
| `midDeficit`, `midDifference`, `recoverSplit` | An accurate turn gives the first withholding p directly from Y. The two examples differ by 300 units at the intermediate contact for the same meter zero. Even with different specimen zeros, final minus intermediate meter readings give 20q. A known total then determines both p and q. |
| `inclusiveTie`, `boundedSeparation`, `excludeReader` | Borrowing 15 ticks and returning them gives identical readings at both contacts whether the material or the reader did it, if both stores are included. Excluding the reader leaves a gap of at least 240 at the intermediate contact for zeros within ±30. Differencing across the two contacts distinguishes the stores for any fixed zeros. |
| `touching`, `onlyTouch` | A turn bias of +3 ticks with zero +30 and three retained ticks with zero −30 give the same two readings twice. This pair of offsets is the only overlap inside ±30. |
| `heatTie` | Three ticks delivered to an unmeasured heat sink mimic the +3 turn bias at both contacts even with a known meter zero. Measuring the sink or separately checking the turn mark would test the ambiguity. |

## Solver scope

The [expected output](buffer.expected) has six unsatisfiable queries and three witnesses. Queries 1 through 3 check the final storage, the matched endpoints and the information gained by subtracting the two meter records. Queries 4 and 5 test the two meter boundaries for the reversible pulse. Queries 6 and 7 show the touching offsets and their removal at a bound of 29. Query 8 checks that a 60-unit heat transfer, 2,997 advances and no available residual energy can reproduce the biased record. Query 9 allows a fresh zero at each contact. Two distinct splits then match on meter data alone. The accurate intermediate Y count still separates those histories if available.

## Reproduction

Use Lean 4.14.0 with Std and Z3 4.13.3 in this directory.

```sh
lean Contact.lean
z3 buffer.smt2 | diff -u buffer.expected -
```

The first proof draft had a redundant tactic after simplification had closed the intermediate difference goal. Removing that tactic resolved the compiler diagnostic. No theorem uses an admitted proof.
