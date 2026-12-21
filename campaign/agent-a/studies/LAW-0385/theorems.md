# Theorem and test ledger

|Result|Status and exact scope|Check|
|---|---|---|
|Lens factorization, monotonicity, uniqueness and scaling|Lean, for equal radii through contact|[Work.lean](Work.lean)|
|Affine offset cancellation, gap ratios, cube-root control, cubic moments|Lean algebra. Sampling convergence is separate.|[18 printed axiom sets](Work.log)|
|Finite density-copy sums and two-epoch invariant standard, drift rival|Lean algebra. Equality of Poisson laws is the probabilistic application.|[Experiment](experiment.md)|
|Moment rank, complete degree-five family, selected gates|Exact SymPy and Z3, 14 unsat and 7 sat. Witnesses are local checks.|[Gates](gates.log)|
|Degrees through four fail|Moment rank and previous 260 disk enclosures rerun|[Log](degree.log)|
|Degree five first stable, one loop, all nonnegative additive shifts at p|Analytical argument principle with Arb, 525 bank intervals, 518 locus cells and 1416 exterior disks|[Derivation](selection.md), [exterior](check.log)|
|Area and prior evidence|Validated line integrals with 8192 arcs|[Bounds](measure.log)|
|Spectral positivity fails on entire stable set|Arb strict corner inequalities and analytic discontinuity condition|[Sign check](anchor.log)|
|Thinning, finite positivity and charge|Algebra with finite numerical tests. No interacting QFT construction.|[Controls](statistics.log)|
|Singular rates, offset, no-overlap law|Analytic Poisson argument, Arb constants. Proof of the stochastic limit is written mathematics, outside Lean.|[Rates](clocks.md)|
|Curved equation impulse|Numerical quadrature and refinement, two modes on two backgrounds. No general convergence theorem.|[Refinements](curved.log)|
|Singular clock, ruler, profile, masses and transmission|Synthetic distributions, fixed design. Failure on matter profile.|[Trials](trials.tsv), [summaries](stats.tsv)|
|Lee 52.300 μm, +1/3|Published signed contour with stated interpolation assumptions. Lean verifies only the lower-bound arithmetic.|[Data](force.tsv), [results](force.log)|
|Oscillator control|Standard quantum mechanics, numerical matrix products|[Controls](statistics.log)|

The entire complex analysis and probability argument has not been formalized in Lean. The interval implementation relies on python-flint/Arb and the stated mathematical reductions. [Verification](verify.sh) compares the stored certificates and numerical logs. The expensive disk-search heuristic can be omitted because the independent checker recomputes every inequality from the saved disk parameters.
