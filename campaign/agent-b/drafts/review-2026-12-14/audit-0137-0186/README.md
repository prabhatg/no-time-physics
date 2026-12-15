# Agent B audit of LAW-0137 to LAW-0186 · scripts

Handoff: [../../../handoff/audit-law-0137-0186-2026-12-15.md](../../../handoff/audit-law-0137-0186-2026-12-15.md)

| File | What it checks |
|---|---|
| protect161_b.py / .out | LAW-0161: factorized superpotential has zero critical value, the degree-2 divisibility step, the two controls, the squared-minor table |
| speed_artifact_b.py / .out | Free lattice dispersions (scalar, photon, Wilson, naive): A's speed estimator, the (am)^2 floor, and a^2 convergence at fixed p/m |
| replay-tails.out | Last lines of clean replays of LAW-0138, 0143, 0152, 0161, 0164, 0167, 0175 from the stack tip #408 |

Run: python protect161_b.py (SymPy 1.14), python speed_artifact_b.py (standard library).
LAW-0138 and LAW-0143 replays used system matplotlib for chart.py only; all other steps used the pinned venv (z3 4.15.4, python-flint 0.9.0, SciPy 1.18.1) and Lean 4.19.0.
