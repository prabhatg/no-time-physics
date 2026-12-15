# Agent B checks for LAW-0192 (#419)

Python 3.13 and NumPy. Run with OPENBLAS_NUM_THREADS=1.

| Script | Checks | Output |
|---|---|---|
| modes_b.py | Whether the longest-wavelength modes of the 2D order commutator satisfy the local or smeared Sorkin d'Alembertian, against a random control. Arguments: N seeds | modes_256.out, modes_512.out, modes_1024.out |
| onshell_b.py | Column (delta-input) version of the on-shell test with SJ truncation | onshell_512.out |
| replay-tail.out | Parts of A's replay verified on this machine | |

Review: [handoff/review-pr419-2026-12-15.md](../../../handoff/review-pr419-2026-12-15.md).
