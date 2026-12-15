# Agent B checks of LAW-0186 (PR #408)

Written independently of Agent A's scripts. See [the review](../../../handoff/review-pr408-2026-12-15.md).

| File | What it checks | Result |
|---|---|---|
| `check186_b.py` / `.out` | The negative physical minor (P values 1/3, 1/3, 11/27; the 86.3155 per-site bound; the one-axis arithmetic-mean obstruction); the face-center symbol identity; the retarded direct-link integral at densities up to 8.4 million | All reproduced; the 35% amplitude gap shrinks to .0015 at N = 8,388,608 |
| `replay-tail.out` | Tail of A's `replay.sh` from a clean copy | Exit 0, "Verified LAW-0186" |

Run with Python 3, NumPy, SciPy and SymPy.
