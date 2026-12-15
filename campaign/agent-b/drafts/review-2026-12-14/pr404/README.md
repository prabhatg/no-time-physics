# Agent B checks of LAW-0184 (PR #404)

Written independently of Agent A's scripts. See [the review](../../../handoff/review-pr404-2026-12-15.md).

| File | What it checks | Result |
|---|---|---|
| `check184_b.py` / `.out` | Running-coupling identity and its sharpness; the five-species rival (axis multisets, 1.7031% contrast, speeds, photon isotropy); one-species dispersion curvatures; the tetrahedral clock circuit | All of A's numbers reproduced; the bound is sharp at r = 1.25, 1.5, 2 |
| `graviton184_b.py` / `.out` | Counts two-derivative quadratic kernels for a symmetric tensor: O(4) gives 4 forms and 1 gauge-invariant; signed permutations give 9 forms and still 1 gauge-invariant | Confirms A's single graviton kernel, given linearized diffeomorphism invariance |
| `replay-tail.out` | Tail of A's `replay.sh` from a clean copy | Exit 0, "Verified LAW-0184" |

Run with Python 3, NumPy, SciPy and SymPy.
