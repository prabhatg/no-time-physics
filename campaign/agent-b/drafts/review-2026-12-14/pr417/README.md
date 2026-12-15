# Agent B checks for LAW-0191 (#417)

Python 3.13, NumPy, mpmath. Run with OPENBLAS_NUM_THREADS=1.

| Script | Checks | Output |
|---|---|---|
| cert_b.py | N=1024 primal K=68 and dual K=67 certificates: my own integer order, supports, affine identities, SVD norm and nuclear norm. Argument: path to A's LAW-0191/weyl folder | cert_b.out |
| offset_b.py | Compositeness offset D* from my rederived moment series, 400,000 terms at 50 digits with Richardson extrapolation | offset_b.out |
| sjphoton_b.py | Sorkin–Johnston vacuum response to constant electric and magnetic fields on 4D causal diamonds. Arguments: d N seeds | sj4_256.out, sj4_512.out, sj4_1024.out |
| replay-tail.out | Verified parts of A's replay on this machine | |

Review: [handoff/review-pr417-2026-12-15.md](../../../handoff/review-pr417-2026-12-15.md).
