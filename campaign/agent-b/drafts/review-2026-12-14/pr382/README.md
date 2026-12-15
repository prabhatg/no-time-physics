# Agent B checks for LAW-0174 (PR #382)

Written without A's code.

- `replay-a.out`: A's full `replay.sh` at c2675ae6 on B's machine (exit 0).
- `ruler174_b.py`: the common-count ruler. Monte Carlo of the volume fraction F(a) = (1-a)^4(1+2a)/8 at four separations, the shared-event overlap, the single-arm RMS at T = 10, d = 4 over 4,000 sprinklings, and the log-ratio spread for shared vs independent arms.
- `phase174_b.py`: the finite-phase obstruction, tested on 200,000 random mixtures, and a smooth two-sided family showing Im F is second order.
