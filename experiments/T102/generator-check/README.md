# Joint-generator implementation check

This supplementary deterministic check applies a single dense classical-quantum generator to four transient counter blocks and three absorbing quantum records. The three-level toy Hamiltonian and two local projectors are explicit in check.py. A separate computation integrates the independent pretrigger unitary against the finite counter's completion density. All three terminal density matrices are compared at three horizons. This checks the reduction used by T102 on a small specimen; the large lattice uses the factorized solver.
