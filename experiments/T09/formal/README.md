# Exact statements for the two-probe comparisons

This supplement records algebraic checks for the T09 common-profile model and the logical criterion used by T07. It was added separately from the frozen experimental protocols and supplies no route scores.

## When does A suffice?

Let A and B be readings on the same set of routes. There is a function F on the *attained* A values with B(t) = F(A(t)) on every route t if and only if B is constant on each set of routes sharing an A value. Necessity follows from substitution. For sufficiency, choose one route at each attained A value and return that route's B. Constancy makes the choice immaterial. No continuity or monotonicity assumption is needed for this exact criterion.

The query `equal_A_unequal_B_excludes_transfer` rules out a transfer in the presence of an exact witness pair. The satisfiable control `noninjective_A_control` allows both readings to depend on an unobserved scalar that A does not distinguish. One explicit model is A(t) = (2t − 3)² and B(t) = t for t = 1, 2. A near match in A alone does not exclude an arbitrarily steep or discontinuous F. This supplement does not certify T07's root brackets, monotonic calibration branch, or simulator.

## Why the T09 ratio transfers

Use the finite graph and generator of T09. At each node let s, a, b denote complex source and probe amplitudes. Write r = g_B/g_A, with real g_A ≠ 0. The two local exchange coefficients are c and r c + δ, where c can vary from node to node. The graph hopping and port loss act identically on a and b. For the vector of differences D = b − r a, the evolution satisfies

    dD/dt = L D − i diag(δ) s.

Here L contains the common graph propagation and loss. The two-component source drives are checked after splitting complex numbers into real and imaginary components. The solver also checks that identical complex hopping or loss preserves each proportional pair. Componentwise addition gives the identity for a finite sum of neighboring contributions. These statements permit arbitrary real r.

At δ = 0 and D(0) = 0, each generator power of the launch has D = 0. Analytically, the power-series exponential stays in that closed subspace in finite dimensions. On the collection port, ρ[j,S] is the integral of the common flux weight times the port amplitude j times the conjugate source amplitude. Its real and imaginary parts therefore scale by r and the population by r². Dividing both probes by the same positive collected mass preserves those identities. A nonzero excess contact with occupied source creates a local dark drive. It need not produce a nonzero integrated port discrepancy on every route.

| Evidence | Scope |
|---|---|
| `clock_rules.smt2` | Z3 replay of exact arithmetic for one blind linear term, local dark drive, coherence quadratures and populations, weighted addition, common normalization, nonzero dark drive, and the two fiber checks. Seven negated identities are unsatisfiable and the noninjective control is satisfiable. |
| `ClockRules.lean` | Lean 4.19.0 kernel replay for the equivalence on attained readings (`ClockRules.transfer_iff`), a common additive scaling through any finite sum (`ClockRules.scale_sum`), and abstract generator-power induction (`ClockRules.invariant_powers`). The first proof uses classical choice. Lean reports no axioms for the other two. |
| Mathematical argument above | Extension from local terms and generator powers to the continuous propagator and integrated port density. Convergence and the continuous integral are outside the SMT queries. |

The derivation assumes a single-excitation, linear generator, common real contact ratio at every active site, source-only launch, and a probe-blind receiver. External propagation and rest calibration in the numerical model use the supplied time and action units. These results identify an apparatus symmetry. They do not fix an absolute interval, identify which physical clock reads it, or determine ℏ.

## Replay

From this directory, run `python3 check.py`. It invokes the Z3 executable when installed and otherwise uses the libz3 C API through Python's standard library. The recorded run used CPython 3.12.16 and libz3 4.13.3.0. Each named query and its expected answer is checked in order. The same SMT-LIB text can be passed directly to `z3 -smt2 clock_rules.smt2`.

Run `lean ClockRules.lean` using Lean 4.19.0, the version used by the project's G42 supplement. Only the Lean distribution is imported. The archived `lean.log` lists the release commit and the axioms of all three theorems. The official Linux x86-64 distribution used for the replay had SHA-256 `6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe`. [Lean release](https://github.com/leanprover/lean4/releases/tag/v4.19.0)
