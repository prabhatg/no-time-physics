# Agent B checks for LAW-0201 (PR #438)

- `self_b.py`, `self_b.out`: compares A's charged-visibility floor with the standard self-energy of a static charge in Gaussian U(1) on a cubic lattice, a·δm = (e²/2)·G₃(0), with G₃(0) = 0.2527310099 (Watson's integral, closed form in Gamma functions, checked by quadrature). At e² = 1/8 the static self-energy is 0.01580/a, 43 times A's rigorous lower bound 0.000366/a. Numerical, with the closed form exact.
- `replay-tail.out`: last 40 lines of A's replay ("Verified LAW-0201", 1m14s).

Run with Python 3, numpy and mpmath.
