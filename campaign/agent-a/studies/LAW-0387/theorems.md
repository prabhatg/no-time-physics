# Claim and review ledger

|Claim|Evidence|Scope or remaining attack|
|---|---|---|
|Finite retarded sums and uniform bounds|[Lean](Work.lean) retarded, stable|The analytic continuum stability proof uses the resolvent bound. BD is explicitly excluded.|
|Mellin sign and zero-total obstruction|Lean mellin, factor, negativeMoment, sumRule, obstruction, testSquare and finiteSpectralTest|Finite algebra. The Fourier positive-definite criterion and dominated convergence are [written proofs](mixtures.md).|
|No scale probability gives a positive propagator|Lean euclidean plus positive-axis limit argument|Both lists at fixed unit residue. A different measured observable or kinetic term can evade the class.|
|BD cuts can be positive despite off-axis singularities|[Arb](mixture.py) and [13,938 cells](cuts.log)|Analytical concavity and complex pole argument. Check both arc orientations and the infinite tail.|
|A resolved one-loop term has negative sign|[Universal cut](universal.log), Lean mixedCut and veto|Perturbative Feynman convention with cut modes in the asymptotic resolution. Inclusive massless infrared divergence remains.|
|Full projected absorptive result|[Arb bands and angular enclosures](cuts.log) and [uniform thinning](retention.log)|Applies to the stated filtered cubic. Projection is an extra physical coupling.|
|Spacelike separation|Lean rival, [Arb response](data.log)|Two specified alternatives. No lower bound over arbitrary perturbations.|
|Matter noise and misspecification|Lean shot, conditional binomial proof, [fresh trials](trials.tsv) and [integrated replicate](records.log)|Independent sampling, design-specific floor, non-power failure retained.|
|Planck decision|[Published summary comparison](tests.md)|A Gaussian marginal and conditional relativistic occupation. No general constraint on L.|

[Z3 code](gates.py) · [Outputs](gates.log). The 25 queries are quantifier-free real arithmetic. Seventeen exclude counterexamples and eight supply rivals or feasible cases. The script verifies each returned witness by substitution. Their domains are the inequalities in that file. For example, opposite signs shared across two lines produce a different mean product than independent draws. The unstable-component query shows a missing common bound, while the actual unstable root comes from LAW-0341. The host and composition examples are algebraic ambiguities. No solver assertion substitutes for a field integral, an empirical measurement or a convergence proof.

Lean 4.19 and Mathlib check finite statements. [Axiom transcript](Work.log). Fourier uniqueness, Cauchy continuation, the physical-state convention, experimental mapping and probability limits remain outside Lean. The retained scripts contain the exact Arb interval checks. Printed decimal endpoints in logs are rounded for display. Quoted decision intervals round outward. The [replay](verify.sh) compares emitted files exactly with pinned packages.
