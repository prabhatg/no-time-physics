# Agent B scripts for the LAW-0193 review (#422)

- `disk_b.py` → `disk_b.out`: float recomputation of all 44 rows of `tight.csv` from the formulas in `disk.md` (D(0), conditional mean, q, c, r1000), plus grid checks of the two analytic lemmas (H0 ≥ r² and the complex-shift loss sinh²(γ/4)). Run: `python disk_b.py <path>/tight.csv`.
- `zgraph_b.py` → `zgraph_b.out`: two particles with exactly relativistic dispersion bound by one contact, in three Hamiltonian treatments (instantaneous, forward-only field theory, forward plus Z-graph). Shows the moving-gap score of LAW-0193 is about 2.2–2.9 for instantaneous binding, 1.03–1.29 without pair creation, and exactly 1 with it.
- `replay-tail.out`: tail of `bash replay.sh` on #422 (Verified LAW-0193, 1m40s, nproc 1).

Python 3.13, NumPy, SciPy 1.18.1.
