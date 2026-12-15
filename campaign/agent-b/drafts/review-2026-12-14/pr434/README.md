# Agent B checks for LAW-0199 (PR #434)

- `cone_b.py`, `cone_b.out`: independent numpy evaluation of the soft light speed for A's rounded stencil. Reproduces the η root and the axial overspeed, and shows that at η=0 the defect closes like 1/log W (W=8..128). Numerical.
- `front_b.py`, `front_b.out`: over local separable stencils with up to eight cosine terms, the smallest charged group speed compatible with c_IR≈1 is about 1.05c. Nelder–Mead search, numerical, not a proof. Uses `conelib.py` (the shared functions from `cone_b.py`).
- `replay-tail.out`: last 40 lines of A's replay ("Verified LAW-0199", 4m19s).

Run with Python 3 and numpy and scipy, one thread.
