# Reproduce LAW-0486

[Decision record](https://github.com/prabhatg/no-time-physics/commit/b66689420b06e77dc37a13ec53fdbebaf9aa8778) · [Lean check](https://github.com/prabhatg/no-time-physics/actions/runs/52016362734)

From campaign/agent-a/archives, on Linux with CPython 3.12 and libz3.so.4, run the following. The full proof check needs Lean 4.19.0 and the matching Mathlib on LEAN_PATH. Use the numerical-only switch below when Lean is absent.

~~~bash
sha256sum -c LAW-0486.sha256
tmp=$(mktemp -d)
unzip -q LAW-0486.zip -d "$tmp"
cd "$tmp/LAW-0486"
bash verify.sh --skip-lean
# With Lean and Mathlib available
bash verify.sh
~~~

Local replay uses Python 3.12.16 and Z3 4.13.3.0 via ctypes, no pip dependencies, no network or random seeds. The workflow uses Ubuntu's system libz3 and separately verifies Lean. The [Lean source](Work.lean) and [kernel reports](Work.log) cover 14 conditional results. They include equality of history scores, finite mixture interchange, alias exclusion, power for identical laws, visibility, lag, deletion, selection, scale, required and reachable support, failure floor, work balance and loop phase. The quantum reduction to those premises, diagonalization, sine optimum, physical mapping and statistics are analytical or numerical. No solver proves an experimental premise.

[SMT checks](checks.py) and [log](checks.log) give 26 SAT, 76 UNSAT, zero unknowns. Run python3 checks.py --queries for the exact SMT-LIB. The SAT cases use explicit rational witnesses, with endpoint filter probabilities checked independently. Integer span, alias and lag cases run through 16, order averages through eight arms, and all logical pairs use bounded rung labels. Two exact binomial threshold comparisons per test check integer arithmetic with coefficients computed by Python. Z3 also checks the Bloch disk and universal selection inequality. The solvers do not evaluate the raw experiment or certify floating quadrature.

* [Machine](machine.py) and [log](machine.log) check reachable shifts, optimal sine vectors, phase quadrature and exchange blocks including nulls. [Score](score.py) and [log](score.log) use exact binomial sums and a Gaussian summary from [inputs](inputs.csv). [Figure](figure.py) reads that same row.
* Separate mathematical and physical reviewers received the respective models without the main evaluator. Their [amplitudes](mathcheck.py) and [binary Ramsey checks](physicalcheck.py) reproduce the adaptive mixture and expose a boundary, correlated kicks and an acceptance rival. Their [math](mathcheck.log) and [physical](physicalcheck.log) logs are deterministic. Independent review of the later optimal-span synthesis and the loop design by Agent B remains open. Internal floating checks require 1e-12. Rendered logs are compared byte for byte.
