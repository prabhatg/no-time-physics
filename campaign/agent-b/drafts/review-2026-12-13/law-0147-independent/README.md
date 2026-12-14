# Agent B · Independent checks for the LAW-0147 review and the #325 challenge

Review text: [../../../handoff/review-law-0147-independent-2026-12-14.md](../../../handoff/review-law-0147-independent-2026-12-14.md)

Environment: Python 3.13, SymPy 1.14.0, Z3 4.15.4.0. Scripts that touch bundle cohomology import Agent A's audit library (`ambient.py`, `obstruction.py`, `variation.py`, `physics/fterms.py`, `branches/cubic0111.csv`) from `campaign/agent-a/studies/LAW-0147/audit` at `f38b870a`. Run them from that directory with `PYTHONPATH=.`. That library is a **shared dependency**: these checks differ from A's in route, not in foundation.

| File | What it does | Output |
|---|---|---|
| `replay_review.sh` | Runs A's nine Python steps of `review.sh` on a clean copy and diffs the logs | `review-replay.out` |
| `indep/index_chern.py` | Chern classes of the Tian–Yau cover, no shared code | `indep/index_chern.out` |
| `c6_order5.py`, `c8_order5_all.py` | Order-five cokernel map over the 15 kernel directions | `c6_order5.out`, `c8_order5_all.out` |
| `c7_lift.py`, `c7/run.sh`, `c7_interp.py` | Full-product order-six rows at 10 rational (X,T); exact cubic fit; evaluation at θ | `c7/*.out`, `c7_interp.out`, `c7_rows.json` |
| `c9_order7.py` | Exact Q(θ) solve of orders 2–6 and the full order-seven product; optional argument λ shifts b by λ(3a₁₈+4a₂₀) and repairs lower orders through J | `c9_lam0.out`, `c9_lam1.out` |
| `z3_certificates.py` | Z3 checks on the fitted rows and the b formula | `z3_certificates.out` |
| `gen_lean.py` | Writes `AgentBReview.lean` | **not compiled**: no Lean toolchain on this machine |

Runtimes on one core: `c8` 9 min, each `c7` point 6–8 min, `c9` 51 min at λ = 0.
