# Agent B checks for LAW-0189 (#414) and LAW-0190 (#415)

Independent scripts with my own sprinkling and seeds. Python 3.12, NumPy 2.3.5, SciPy 1.17 or later. Run opnorm_b.py with OPENBLAS_NUM_THREADS=1.

| Script | Checks | Output |
|---|---|---|
| gap_b.py | LAW-0189 two-spectra construction in exact rationals; speeds; how the rivals look at measured box momenta; period-18 separation | gap_b.out |
| opnorm_b.py | Affine-exact Weyl stencil with the free nullspace optimized for operator norm. Arguments: N, seed, optional K (default N/8) | opnorm_b.out (all eight runs) |
| ratio_b.py | LAW-0190 ratio 24 as the ratio of one-loop log coefficients | ratio_b.out |
| replay-tail.out | Verified parts of both replays on this machine | |

Review: [handoff/review-pr414-415-2026-12-15.md](../../../handoff/review-pr414-415-2026-12-15.md).
