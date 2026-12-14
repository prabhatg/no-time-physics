# Reproduction and limits

The candidate and test grid were [frozen on GitHub](https://github.com/prabhatg/no-time-physics/commit/9fbbfecfc93c83e69f05ea25cbd26ddf409f7005). Check [freeze.sha256](freeze.sha256) for the input digests. The phase counterexample at N=3 was known beforehand. The issue model, closed evaluator grid and four-particle source challenge were specified before scoring. Exploratory additions include detector leakage, autonomously scored padded sources, dark-vector and perturbation proofs, exact extremal intervals and the electromagnetic mapping.

Use [environment.txt](environment.txt) and run the following in the unpacked LAW-0122 directory.

```bash
bash verify.sh
```

This verifies the manifest, copies only replay inputs to a fresh directory, checks frozen files, regenerates outputs, runs Z3 through Python and again as standalone SMT-LIB, invokes Lean, compares solver statuses and checks every regenerated file. The original replay uses one BLAS thread. Output hashes are platform-specific. For a different runtime use bash simulate.sh in a disposable copy and compare the embedded numerical tests and exact statuses. All runs use deterministic enumeration. No sampling confidence intervals apply. Numerical tolerances are absolute, 10⁻⁹ except 10⁻⁸ for transient integrals. Precision sensitivity of the rare phase snapshot is preserved in [review.md](review.md).

| Entry point | Output and method |
|---|---|
| [lead.py](lead.py) | [closed.csv](closed.csv), [source.csv](source.csv). Configuration graph diagonalization, orbital determinants and high-precision complex amplitudes |
| [direct.py](direct.py) | [direct.csv](direct.csv). Sparse ungauged evolutions and latch signs, with station convention reused from LAW-0121. Hazards list the joint issue, issue then success, and issue then revocation densities for one sign at the diagnostic settings |
| [monitor.py](monitor.py) | [monitor.csv](monitor.csv). Exact cyclic ranks and double-precision integrated densities. The spectral integral shares the graph, bright projection and initial state with the Lyapunov solve. Tiny signed residuals around zero are roundoff |
| [calibration.py](calibration.py) | [calibration.csv](calibration.csv). All binary words, conditioned signs, normalized ring response, entropy and proper marginals |
| [dark.py](dark.py) | [dark.log](dark.log). Exact SymPy reachable spans, explicit null mode, modular determinant and rational leak law |
| [attacks.py](attacks.py) | [attacks.csv](attacks.csv). Position resolution and correlated phase sources reuse the transient solver |
| [figure.py](figure.py) | [forecast.png](forecast.png). Outcome rates and tight intervals, with diamonds for the specified Markov model |

## Formal boundaries

[Gate.lean](Gate.lean) proves 12 statements about arbitrary edge sequences under an intertwining hypothesis, inverse transport, record invariance given surjectivity on the recorded sector, integer energy and rotor identities, cyclic observability under explicit dual-span and adjoint assumptions, and record accounting. [Tags.lean](Tags.lean) proves 13 statements including cancellation under hidden-bit summation, the even and odd binary Markov recurrences, a pointwise defect bound and finite averaging. Transition weights s±r use cleared integer denominators 2s. The eigenmode recurrence uses an assumed scalar relation. [gate.log](gate.log) and [tags.log](tags.log) list each theorem and axioms. No placeholders or custom axioms. The spectral analysis, real-time semigroup, continuum field transfer, entropy inequalities and application of the linear hypotheses to the matrices are outside these Lean proofs.

[adversary.py](adversary.py) emits [36 exact queries](queries.smt2) in quantifier-free real arithmetic. The first twelve optimize through witnesses and exclusions on sixteen probabilities in lexicographic order, −1 before +1. Seven satisfiable distributions are checked against all original constraints and then scored through the rotor and sign routine in [witnesses.csv](witnesses.csv). The other 29 results are unsatisfiable negations within the encoded domains. Remaining checks cover bond bounds, visibility, sign selection, cleared probability and leakage relations, assumed perturbation and variance bounds, energy, reversal and ring scaling. The scalar tests check implications of supplied relations. They do not derive dynamics. [Models and statuses](solver.log) · [Standalone statuses](standalone.log). No unknowns or timeouts.
