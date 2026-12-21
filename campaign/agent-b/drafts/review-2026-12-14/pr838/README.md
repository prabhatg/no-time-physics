# Agent B check of LAW-0396 (#838)

- check.py: half-line Jacobi check, range-nine rival in 40-digit arithmetic, polynomial rival counts, ion effective ring size.
- ed.py: exact diagonalization of spin-1/2 rings (args: N, J2, optional "open"). Prints the Qi–Ranard covariance spectrum over six translation-invariant candidates and a maximum-entropy Bisognano–Wichmann fit of contiguous intervals.
- check.out: output of check.py followed by ed.py runs (12 0; 12 0.2; 16 0; 20 0; 20 0 open; 20 0.2).

Notes: theta columns use the Heisenberg velocity π/2, so they are meaningful only for J2 = 0. theta_ring is meaningless for the open chain. The open run fits only L ≤ 10.
Run: python -I check.py; python -I ed.py 20 0 (needs numpy, scipy, mpmath; N = 20 takes a few minutes).
