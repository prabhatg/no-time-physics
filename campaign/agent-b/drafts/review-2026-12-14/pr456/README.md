# Agent B checks for LAW-0210 (PR #456)

- `moments_b.py` / `moments_b.out`: M0, M1, C, W and pi^2 M1/M0^2 for the uncompensated k=5 control, using Agent B's LAW-0208 allocation code (`ceil_lib.py`, taken from `../pr452/ceiling_b.py`).
- `herbst_b.py` / `herbst_b.out`: the pi^2/2 integral, the margin under the spinless, Brown-Ravenhall and Dirac-Coulomb constants, four radius conventions, band disjointness and the contact table.
- `singlet_b.py` / `singlet_b.out`: direct quadrature of A's singlet kernel (pi^2/4-5) and the electron-only polarization insertion.
- `replay-nolean.sh` / `replay-tail.out`: A's replay with only the Lean (Mathlib) lines removed, and its output. Lean was not run because Mathlib v4.19.0 is not installed here.

Needs mpmath.
