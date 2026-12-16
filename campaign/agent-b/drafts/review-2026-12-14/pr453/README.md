# Agent B checks for LAW-0209 (PR #453)

- `crit_b.py` / `crit_b.out`: zero-energy critical couplings for the Gaussian (2.684005) and Yukawa (1.679808) wells, and the onset cutoff and eta.
- `pole_b.py` / `pole_b.out`: Coulomb boundary-action pole for the four single levels and the three-reading mixture.
- `tail_b.py` / `tail_b.out`: shear and soft sums for both infinite tails, the causal momentum and its 18.7% and 186% misses.
- `records_b.py` / `records_b.out`: recount of `records/detectors.csv` (run with the CSV path as argument).
- `replay-tail.out`: last 40 lines of A's replay.sh (passed in about 1 minute).

Needs numpy, scipy and mpmath.
