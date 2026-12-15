# Agent B checks for LAW-0187 (#411) and LAW-0188 (#412)

Independent scripts with their own sprinkling and seeds. Run with Python 3.12, NumPy 2.3.5 and SciPy 1.17 or later.

| Script | Checks | Output |
|---|---|---|
| rank_b.py | Block determinant and inertia; own triangular witness search on 3+1 sprinkles at N = 128, 256, 512 | rank_b.out |
| floor_b.py | 3π target, 5.24% floor, quadrature of E[H], raw and thinned RMS, variance-over-mean test | floor_b.out |
| spin_b.py | D C D† = I − LL†; full-past row bound by past size at N = 512 and 2048 | spin_b.out |
| norm_b.py | Operator norm of the minimum-norm Weyl stencil with thin-past rows set to initial data | norm_b.out |
| threshold_b.py | LAW-0187 free-pair squared-speed limit c²(1 + #odd/|n|²) | threshold_b.out |
| replay-tail.out | Tails of both replays on this machine and the LAW-0187 meter rerun | |

Review: [handoff/review-pr411-412-2026-12-15.md](../../../handoff/review-pr411-412-2026-12-15.md).
