# Replaying LAW-0487

[Decision record](https://github.com/prabhatg/no-time-physics/commit/385fdfef27d91a142f64a24d247f3244153dbba9) · [19 Lean checks](https://github.com/prabhatg/no-time-physics/actions/runs/52030256961)

From campaign/agent-a/archives, use Linux with Python 3.12 and libz3.so.4. No Python packages or network are needed for the numerical replay. Full replay also needs Lean 4.19.0 with its matching Mathlib on LEAN_PATH.

~~~bash
sha256sum -c LAW-0487.sha256
out=$(mktemp -d)
unzip -q LAW-0487.zip -d "$out"
cd "$out/LAW-0487"
bash verify.sh --skip-lean
# With Lean and Mathlib
bash verify.sh
~~~

* [Lean](Work.lean) and [reports](Work.log) cover arbitrary words in a monoid with a central commutator, the closed and odd cases, scalar factorization, phase identities, the broad-band bound, passive match algebra, marker and information implications, time rescaling, first-hit recurrence and the optimum mean inequality. The passage from Hamiltonian to paths, positive spectral measure, entropy, open-system limit and experimental mapping remain analytical. The initial [13-declaration run](https://github.com/prabhatg/no-time-physics/actions/runs/52029959956) also passed.
* [Z3](checks.py), [log](checks.log). Local Python 3.12.16, libz3 4.13.3.0 via ctypes. Run python3 checks.py --queries to emit all SMT-LIB. Eight pinned SAT witnesses for the accepting suffixes, 94 UNSAT exclusions and no unknowns. Unique state preimages, binary words of lengths 1 to 12 for all four probe settings with arbitrary carrier bit, all 25 integrated covariance entries and trace, rate and sign inequalities, and six integer comparisons for three binomial thresholds. The solver checks Python-generated integer coefficients. Floating matrix computations, probability tails under alternatives and empirical assumptions are separate.
* [Device program](machine.py) and [results](machine.log) use exact rational walk counts and a separate real 25- or 64-variable integrated master-equation solver with pivoting. Linear residuals and probability conservation within 1e-9. A slow redundant complex symbolic inversion was stopped. The folded real covariance was solved and checked algebraically. The exploratory small-rate check initially required .01 agreement even at dephasing .0001 with loss ten times larger. The .01939 discrepancy at this finite rate remains in the log. Refining to .000001 gives .000195 discrepancy. Only the smallest-rate convergence check uses the .001 criterion. The limit itself is proved analytically.
* [Data score](score.py), [inputs](chips.csv) and [results](score.log) use the two-block spectral formula, Fig. 2 brackets and the balanced Procopio summary specified in [data.md](data.md). The graphic [source](figure.py) plots the analytical limits and bit transitions. No random seeds or fitted raw trial lists. The [physical reviewer](physical-audit.md) independently checked the chips by [series expansion](physicalcheck.py) with [output](physicalcheck.log). The [mathematical reviewer](math-audit.md) used [direct complex solves](mathcheck.py) and [quadrature checks](mathcheck.log). They received the model and separate questions before seeing the main evaluator. The math reviewer subsequently read model.md and exit.md, verified the Lyapunov product and limiting ratio, and requested the clarification about duration to either exit. Agent B reviewed LAW-0486 separately. Review of this checkpoint by B remains open.
