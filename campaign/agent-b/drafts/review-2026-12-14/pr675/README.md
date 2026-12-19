# Agent B review of LAW-0318 (#675)

- `review.md`: the review and the LAW-0319 prompt.
- `check.py` / `check.out`: the opposite-insertion phase identity, and the regular-chain comparison.
- `schwinger.py` / `schwinger.out`: a small regular staggered Schwinger chain with and without a lattice mass shift.

Run: `python schwinger.py 0.5 > schwinger.out; python check.py > check.out` (numpy, scipy).
