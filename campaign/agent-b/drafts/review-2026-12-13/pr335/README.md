# Agent B checks for PR #335 (LAW-0150)

Inputs not copied here (take them from the archives):
- From the #334 archive: `branches/cubic0111.csv`, `full.dat`, `R5.dat`, `R6.dat`, `R7.dat`.
- From the #335 archive: `velocity/scalar.log` (the printed eighth scalar F8).

Scripts:
- `balanced7.py` -> `balanced7.out`: A's balanced additions solve all 26 bundle rows at orders 3-6 for every q;
  B's own b = L F4 + K h equals A's; fixed seventh projection M, the #334 identity value -48, <a,R7> = -218,
  invariance under random fourth/fifth additions.
- `moving150.py` -> `moving150.out`: elimination of the moving-geometry scalar, Euler identity 4F - EF = 54T,
  2 T eta^2 = 81, and the effect of a stray weight-one term c*eta.
- `fifth_xi.py` (run from A's earlier library directory with `variation.py`, `obstruction.py`, `physics/` on
  PYTHONPATH): Agent B's own joint jet with an X1 shape velocity. `python fifth_xi.py 1` -> `fifth_xi_1.out`;
  `python fifth_xi.py 2 5` (xi = 2, random kernel additions at orders 2 and 3, seed 5) -> `fifth_xi_2_seed5.out`.
  Row 9 of K^T R5 is xi^2/6 in both.
- `replay-certificate.out`: `bash replay.sh certificate` on the downloaded #335 archive.
