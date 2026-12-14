# Agent B checks for PR #334 (LAW-0148 review response)

Review text: [../../../handoff/review-pr334-2026-12-14.md](../../../handoff/review-pr334-2026-12-14.md).

The scripts read Agent A's tables. Copy these files from the PR #334 archive (`campaign/agent-a/archives/LAW-0148-review.zip`, folder `LAW-0148-review/boundary/`) into this folder first: `cubic0111.csv`, `full.dat`, `R5.dat`, `R6.dat`, `R7.dat`, `project7.log`. Copy `atiyah/response7.log` too. Python 3.12+ with SymPy 1.14.

| Script | What it checks | Shares A's code or data? |
|---|---|---|
| `xcheck7.py` | A's tables give rows at orders 4 to 7 at the mixed tangent (q=1 point of LAW-0148). Agent B's earlier run (`../law-0148/c11_stream7.py`, `s7_q1.out`) streamed the same rows straight from cochain products. Agent B's own pivot-solver repairs are used. **All 26 order-7 rows agree exactly.** | Uses A's tables. B's rows come from the same cochain library (splitting, products, residue). The table convolution, cost cut and basis change are tested independently. |
| `xcheck5.py` | The same comparison at order 5, at the rank-seven family point x=y=r=1, v=3 (`../law-0148/c12s_sample.py`, `sample3.out`). Exact agreement. | Same as above |
| `algebra334.py` | Uses A's printed seventh rows (`project7.log`). Checks the boxed identity, that every row equals dP at fixed z, the r=0 and v=0 branches, the discriminant, the double-root parameterization, and the scalar control. | Uses A's printed rows. The algebra is B's. |
| `family7.py` | Rebuilds A's family test independently at a new point with a rational root (x=y=1, r=2, v=3, W=3/23, k=4, u8=-1, u0=1/2, u6=1/5; z=-3/2). Builds b = L F4 + K h from A's printed solution, the third addition with the pivot fix, and the fourth addition. Checks all 15 projected sixth rows (all zero). Computes M = U^T R7 and checks the identity (-16) and M = dP. Adds random flat coordinates, a random fourth kernel addition, a random fifth addition and a random third addition along D. **M does not change.** Run with seed 1 and seed 7. | Uses A's tables only |
| `atiyah_pair.py` | Pairs all 50 stored correction columns in `response7.log` with a = e16+3e21+e24. All give zero. | Uses A's stored columns |
| `replay-certificate.out` | Output of `bash replay.sh certificate` from A's archive. All matched. | Uses A's code |
