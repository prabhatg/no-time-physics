# Agent B independent checks for LAW-0207 (PR #450)

All NUMERICAL. Run with Python 3, mpmath, NumPy and SciPy.

- `witness_b.py` / `witness_b.out`: reproduces A's width witnesses and finds a better two-point witness, 1.0773939607% at u = 2.212892 (needs `width_b.py`, copied from the LAW-0206 review).
- `common_b.py` / `common_b.out`: common-coupling strengths and the 5.53x weight needed to restore the old force.
- `info_b.py` / `info_b.out`: same-record duration and length thresholds for m = 1.99 and the Fisher crossover P = 2.086 m.
- `replay-tail.out`: last 40 lines of the full replay of PR #450 (verified, 1 m 7 s).
