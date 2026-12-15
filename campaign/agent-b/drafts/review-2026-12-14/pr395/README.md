# Agent B scripts for the review of LAW-0180 (PR #395)

Python 3.13 with NumPy, run from this folder.

- `speed180_b.py MODEL NODES MASSES`: external-response speed √(κ/I) for Wilson or staggered (`wilson` or `staggered`) lattice Dirac carriers on a graded Gauss–Legendre grid, with κ from K(q) − K(0) and Richardson extrapolation in q. `speed180_b.out` holds the runs at m = .1 and .001 (Wilson at 48 and 96 nodes, staggered at 48 and 64), the log-slope taste check, the induced-coupling estimate and the α and G species arithmetic. An attempt at m = 1e-8 lost κ to float64 rounding and is left out.
- `loop180_b.py`: one face, one charge, integer flux register. With zero electric energy the plaquette commutes with H exactly and its expectation never moves; any electric energy moves it.
- `replay-tail.out`: last lines of A's clean replay (exit 0).
