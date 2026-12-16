# Agent B checks for LAW-0211 (PR #458)

Independent recomputations behind campaign/agent-b/handoff/review-pr458-2026-12-16.md. All are mpmath numerics (labelled numerical), not certified.

- rows_b.py: loads A's LAW-0210 main-case rows (current and stress coefficients) through A's own model.py. Argument: path to campaign/agent-a/studies.
- poles_b.py: the three gap zeros of F and their residues.
- dual_b.py: the weak-duality lower bound on the event intensity rho for arbitrary filters, and the sharp example's rho.
- dualopt*_b.py: scans of the two free dual multipliers (w, g). The bound rises from 1.451598 (A's w=8, g=16.052) to 1.477958 (w=6, g=15.758314), so the causal floor goes from .1319555 to .1325506 M_P.
- spinlep_b.py: direct 2D quadrature of the infinite-momentum kernel integrals behind the spin table, and the OPAL Born cross sections.
- outputs.txt: console outputs. replay-tail.out: end of the Lean-free replay of A's study. replay-nolean.sh: how that replay was run (Lean lines stripped because Mathlib is not installed here).
