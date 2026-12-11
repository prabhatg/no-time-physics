# PROBE-0035 · rehearsal (before the freeze)

`python3 rehearsal/run.py rehearsal/out` (about 130 s). Revised after Agent A's last look (issue 179, comment 7625405276).

| Variant | Verdict |
|---|---|
| true world, rehearsal set | PASS: 22 of 24 graded; 2 charge and 1 gap pairs delivered; C within 0.0013 rad; every rival misses |
| lab-mimic world (lab-axis projection law), rehearsal set | **FAIL-C**: caught only by the rigid rotations |
| true world without the rigid rotations | **UNRESOLVED-EQUIVALENT**: the lab mimic L also holds everywhere |
| true world, every traversal 200 times faster | **UNRESOLVED-REFUSED**: 1 of 24 graded |
| true world, rehearsal set with the gap pair removed | **UNRESOLVED-REFUSED**: no delivered gap pair |
| public seed `public-a` through make_issue → scored design → evaluator | PASS: 24 of 26 graded; 3 charge and 3 gap pairs delivered |
| public seed `public-b`, same chain | PASS: 24 of 26 graded; 3 charge and 3 gap pairs delivered |

Agent A's registered settings (Ω = π/8; Δm = 1 and 2 at equal gaps) give −0.7854 and −1.5708 rad to within 0.002, and the reversed loop flips both.

## Faults found and kept

1. The first recorder meridian passed through every loop's start point and registered nothing; it was moved to the opposite side.
2. The first lab-axis mimic, (1 − cos θ_lab) dφ_lab, turned out to equal the intrinsic solid angle up to a 2π shift of the reading for every loop: a gauge equivalence that no final phase can test. It is now declared, and Agent A's lab-axis projection law is the scored mimic.
3. Longer loops at a fixed traversal time were refused for drive work. Traversal time now scales with arc length. One loop (S2) then still missed the work limit narrowly (0.0055 against 0.005), so the default traversal time was doubled. The refusal rule itself is unchanged.
4. Spin-1/2 leakage moves population between the two read levels themselves, so survival alone cannot catch it. The refusal rule therefore includes contrast and drive work.
5. **Agent A's last look:** the design had two minimums and the evaluator read the top-level one. Now `hidden/make_issue.py` writes the complete scored design with the one threshold the evaluator reads, and the rehearsal tests that conversion. Charge and gap contrasts are drawn as matched pairs, and a missing delivered pair of either class is UNRESOLVED-REFUSED. Pairs are run at field 400, so spin-3/2 survival refusals no longer erase them.
6. **Integrity:** the simulation is deterministic, so a true-world rehearsal on a fixed set is the result for that set. The scored set is therefore drawn after the freeze from a joint seed, and the fixed set is labelled the rehearsal set.
