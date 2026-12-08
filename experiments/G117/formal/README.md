# Exact checks

Lean proves local-epoch cancellation in integer clock units. Z3 excludes two distinct common-delay/intercept pairs given exact echoes with distinct slopes. The two-color counterexample drops the common-delay assumption. Run `lean formal/Ledger.lean` and `python3 formal/check.py` from the experiment directory. The expected SMT answer is `unsat` for the negated claim. Lean 4.19.0 was checked on the delivered files.
