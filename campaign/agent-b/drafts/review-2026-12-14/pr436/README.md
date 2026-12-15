# Agent B checks for LAW-0200 (PR #436)

- `grav_b.py`, `grav_b.out`: (1) the exact polynomial identity 2(1−2u)² + 8u(1−u) = 2 behind Z = 2B (sympy, exact); (2) an independent Brillouin-zone average of A's frame coefficients B and A on the elementary stencil for W = 8 to 256. Reproduces B/A = +18.74 at W = 64 and shows it settles near +18.3, while both coefficients scale like the cutoff squared per volume. Numerical.
- `replay-tail.out`: last 40 lines of A's replay ("Verified LAW-0200", 2m20s).

Run with Python 3, numpy and sympy.
