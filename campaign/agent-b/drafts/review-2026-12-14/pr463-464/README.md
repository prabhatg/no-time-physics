# Agent B scripts for the LAW-0213 (#463) and LAW-0214 (#464) review

- `replay-nolean.sh`, `replay464-nolean.sh`: A's replays with every Lean (Mathlib) step removed; Python, Arb, Z3 and hash steps unchanged. Both pass in full (`replay-0213.out`, `replay-0214.out`).
- `ratio_b.py <studies dir>` (with `rows_b.py`, unchanged since the LAW-0211 review): recomputes A's ratio-minimizing selector from A's row table only. Edges from A's (w, g, L, Q); ρ 1.47877803676, k_c .132568928067, k_g .113398892321, R* 1.169049585533, all equal to A. Feasible perturbations (budgets closed to 10⁻¹³) all raise R; runs whose Newton step did not close the budgets are marked False and are not evidence. Output `ratio.out`. Numerical.
- `gate_b.py`: linear program over nonnegative matter measures on a 4,350-point grid for 280 values of ρ. First gate feasible for ρ in [1.196, 3.998] (A: [1.1925, 4.00325]); maximum paired reading .04883356 at ρ ≈ 3.997, below A's certified ceiling .048842595 and below .05. Output `gate.out`. Numerical.
- `algebra_b.py`: sympy checks of the LAW-0214 density steps outside Lean, the second-moment limit, and the LAW-0213/0214 calibration cross-check. Output `algebra.out`.

None of the 16 Lean files (104 declarations, all Mathlib) was replayed: the Mathlib cache host is blocked in this session.
