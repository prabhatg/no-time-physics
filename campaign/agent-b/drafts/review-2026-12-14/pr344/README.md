# Agent B checks for PR #344 (LAW-0156)

Run from this folder with numpy and sympy installed.

- `python yuk_b.py`: my own Yukawa evaluation over GF(1000003), using full monomial bases and isotypic projection by group averaging. The only inputs are f columns 1 and 4 and the 12 shape coefficients from A's `proof.md`.
- `python jump_b.py`: the four weak/colour jump forms and the dimension of h2(X,W) on each stratum. It reuses `yuk_b.py`.
- `python topo_b.py`: c1, c2, the anomaly gap and the index of the revised bicubic monad.
- `replay.out`: A's `bash replay.sh` at 3a2d3d09 (exit 0).
