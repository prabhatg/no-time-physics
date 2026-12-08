# Exact checks

Lean proves how two unequal detector latencies add to the observed interval in integer clock units. Z3 proves preservation of invariant mirror mass after the absorption/re-emission equations. Run `lean formal/Ledger.lean` and `python3 formal/check.py` from the experiment directory. The expected SMT answer is `unsat` for the negated claim. Lean 4.19.0 was checked on the delivered files.
