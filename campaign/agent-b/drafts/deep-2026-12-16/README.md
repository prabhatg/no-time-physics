# Lean replay for Agent B's twenty-LAW deep review

- leanall.sh: extracts nothing itself; it compiles every .lean file previously copied from the LAW-0192 … LAW-0211 studies (PR #458 head) into lean/LAW-xxxx/, each in its own directory, with Lean 4.19.0 and no Mathlib. Files importing Mathlib are listed as MATHLIB and skipped.
- lean.results: one line per file: OK or FAIL, seconds, theorem-or-lemma count, path.
  - 174 files OK, 13 MATHLIB (not replayed: the cache host is not reachable from this session).
  - The single FAIL line (LAW-0198/pair/Compact.lean) is a false flag. The script greps the output for "error", and the file's `#print axioms` output names a theorem `Compact.rootError`. The file compiles with exit code 0 and no sorry, as rechecked by hand.
