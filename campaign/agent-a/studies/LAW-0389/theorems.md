# Theorem and verification ledger

[Lean](Work.lean) · [Axiom output](Work.log) · [Z3](gates.py) · [Solver transcript](gates.log)

|Claim|Scope|Check|
|---|---|---|
|Mean-mass lower bound and minimum-mass upper bound|Finite positive normalized weights. Extension by integration|Lean tangent, jensen, upper. Arb integral in [edge](edge.log)|
|Jacobi action and energy|Interior, first site, geometric zero mode and finite incidence sum|Lean jacobi, boundary, zeroMode, energy, finiteGram|
|Branch projection, balance, recoil|Local rescaling, zero flux, algebraic detuning|Lean tree, flux, recoil. Global derivations in [source](source.md)|
|Minimum linear memory|Hankel determinant positive at every order|Analytical proof, exact SymPy through n=8|
|Minimum coherent support|Connected equal-inertia tree, leaf response, N/m bound|Cauchy inequality, algebraic Z3 contradiction|
|Retardation and nonlinear instability|Finite triangular solution. Rare total-order tail for externally driven unbounded feedback|Analytical proof, induction inequality in Z3, finite example|
|Mass tail and optimum|Positive spectral measure vs calibrated pair at fixed fractional precision|Z3 remainder, Rolle zero count, Arb sign isolation in [measurements](measurements.md)|
|Torque transfer|Positive Laplace kernels in mass squared before signed combinations|Analytical proof and signed-projection witnesses. Geometry integration numerical|
|Evidence upper bound|Bounded iid draws, fixed priors and resolution|Convex exponential moment and numerical inversion in [cosmology](cosmos.md)|
|Emergence degeneracy|Matched joint law and matched priors|Pushforward equality. Scalar posterior identity checked in Z3|
|Ruler ambiguity|Two-component volume family|Quadratic two roots and a third-event observable, [simulation](records.md)|

Lean checks 11 declarations with standard axioms. The initial zero-mode proof failed to rewrite a non-reduced lambda. Explicit reduction fixed it before the successful run. The continuous results here are mathematical arguments with separate numerical checks. Z3 returns 14 UNSAT and 5 SAT on real algebra. In particular the signed and orthogonal-projection examples reverse ordering, the binary and four-way branches both work, threshold absorption has zero momentum, and a sign can be lost by rebuilding. No statement about the full torque likelihood, infinite-dimensional dynamics or stochastic convergence follows from Z3 alone.

## Renormalization check

Ordinary spacetime thinning at fixed retained fraction leaves each internal M intact in the [0388 two-ended limit](../LAW-0388/cone.md). Different a values converge to different spectra with the same rate bound. For the two-bit frequency construction, independent thinning of equal-law Poisson cells preserves exchangeability and changes tie probability, so the accepted distribution stays the same for every chosen block length. Neither mechanism attracts a to .5.

Decimating the **internal** index is different. Minimize $|p-ax|^2+|y-ap|^2$ over the middle site. The minimizer is $p=a(x+y)/(1+a^2)$ and the remaining energy is $|y-a^2x|^2/(1+a^2)$. Thus even zero-frequency internal decimation sends a to its square and admits no fixed point in (0,1). At nonzero frequency the Schur complement is frequency dependent. Static decimation does not define a full dynamical renormalization law.
