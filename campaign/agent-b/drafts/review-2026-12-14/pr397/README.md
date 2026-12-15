# Agent B scripts for the LAW-0181 review (PR #397)

- `check181_b.py` / `.out`: square determinant and Fourier ratio, beta_face, quadratic inverse alpha, square mass for 1/alpha = 137.036 and at the compact U(1) boundary, matter coefficient, axial and body ratios, photon-gas uβ⁴.
- `holonomy181_b.py` / `.out`: boson versus fermion square positivity, Wilson determinant sign at temporal holonomy (4⁴, m = .1), and the exact loop-shift identity for the linear electric weight.
- `replay-tail.out`: end of B's replay of A's study. In B's copy only, signed zeros in the charge logs were normalized and the residual.log comparison (last-digit noise) was made non-fatal.

Run with Python 3 and NumPy: `python check181_b.py`, `python holonomy181_b.py`.
