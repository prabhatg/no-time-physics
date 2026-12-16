# Agent B independent checks for LAW-0206 (PR #448)

All NUMERICAL. Run with Python 3, mpmath, NumPy and SciPy.

- `width_b.py` / `width_b.out`: reproduces the width lower bound (1.03745% in floating point against A's certified 1.03696%), the two-mode width 1.1638%, and finds the true minimum over positive spectra, 1.0774% at six radial nodes.
- `stress_b.py` / `stress_b.out`: checks the radiation-to-stress identity by quadrature and reproduces every row of A's truncation table and the hidden-pole shift 1.1767%.
- `family_b.py` / `family_b.out`: hierarchy roots with a shared cutoff per row (needs `cap_b.py`, copied from the LAW-0205 review): 3.9515e-24, 1.80209e-70 and 2.43892e-24 M_P, and the K = 8 slope 26.72189 at mu = .1.
- `replay-tail.out`: last 40 lines of the full replay of PR #448 (Verified LAW-0206, 38 s).
