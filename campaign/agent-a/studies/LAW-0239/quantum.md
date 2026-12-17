# Does an event record have an energy cost?

[Design](monitor.md) · [Calculations](physics.py) · [Log](physics.log) · [Lean](Volume.lean) · [Independent geometric tests](counts/README.md)

## What the action counts

The constraint F=volγ assigns a continuous additive volume. In a smooth patch one can shrink a region until 0<K∫F<1. Thus equality to an integer for every region is impossible at finite K. A fixed classical flux contributes exp(iθK∫F) to a source functional. This is generally nonperiodic in θ and has zero second cumulant. It does not supply the Poisson characteristic function exp[(exp(iθ)−1)νK∫F]. Quantizing a compact global flux would still require a local counting rule.

Adopt the latter statistics as an additional hypothesis, with ν≥0 dimensionless. At constant density in a flat rest diamond the mean is πνKT⁴/24. The physical rate in electron units would be νK/m_e⁴=3νM²m²/(8m_e⁴). At 20 meV it is 1.3044×10²⁸ν, or 7.2763×10⁵⁶ν events in a diamond one inverse scalar mass long. The supplied electron mass, scalar mass and Planck coefficient are independent. The action fixes none of their ratios. Calibration only gives efficiency times νK. Independent thinning of a Poisson process leaves an exact degeneracy. The [clock and arm tests](counts/README.md) exploit ratios instead.

## An experiment distinguishing two instruments

For two quasi-static histories with means Λ and Λ′, a nondemolition measurement with a real diagonal amplitude for n counts uses

    M_n(Λ)=exp(−Λ/2) Λ^(n/2)/√(n!).

Summing squared amplitudes gives one. Tracing over orthogonal records multiplies the off-diagonal density matrix by the inner product of the two amplitude vectors, exp[−(√Λ−√Λ′)²/2]. Phases or additional environment labels can only lower its magnitude by the triangle and Cauchy inequalities. Independent cells multiply this factor. Coarse graining cells before recording weakens the loss by Cauchy, strictly for unequal spatial profiles at fixed total (two-cell determinant in Lean). Discarding already recorded position labels cannot restore visibility. Local trace preservation leaves the remote marginal unchanged for a tensor-product spectator. Gravity does not automatically supply this subsystem factorization.

For example, swap two cells of means 110 and 90 between the arms, holding external phases and total volume fixed. A total-only detector permits unit visibility. An ideal regional detector permits at most .366956. This is a design in branch space. Position references, coherent preparation, recombination, environmental backgrounds and identical delivery of records need an apparatus. This does not derive a Born rule. A metric model with the same instrument duplicates the result.

## A lower bound for a local Markov instrument

Work around Φ=1 in a locally flat Einstein frame. Hold the Einstein reference cells fixed between alternatives. Put σ=√(3/2) M ln Φ. The Jordan volume per Einstein cell is exp(−2√(2/3)σ/M). The count rate per Einstein four-volume is r(σ)=νK exp(−2√(2/3)σ/M). During an infinitesimal interval the positive no-click and click amplitudes give the Lindblad generator with real local jump

    L(x)=√r(σ(x)),     ∂σL(0)²=2νK/(3M²)=νm²/4.

The square here means the square of the derivative. For any real diagonal subchannels L_j with ΣL_j²=r, Cauchy gives Σ(L_j′)²≥(r′)²/(4r). At zero rate take the uncoupled limit. This bound assumes instantaneous, nonfeedback, Hermitian monitoring. The canonical kinetic operator gives LHL−{L²,H}/2=(L′)²/2 in one coordinate, verified as a differential operator by SymPy. Other functionals of the equal-time field commute. For a momentum projector |k|≤Q, the integrated squared commutator kernel is ∫δ_Q(x−y)²d³y=Q³/(6π²). Thus in the linearized vacuum the minimal rate is

    d⟨H⟩/(dV_g dt_g) = ν m² Q³/(48π²).

No zero-point subtraction removes a positive time derivative. The result is exact for the linearized jumping amplitude in this regulated free-field experiment. For the exponential use the expectation of the squared derivative in a regulated state. Lean checks the coefficient reduction. The field commutator and continuum regulator are analytic assumptions.

At m=Q=20 meV, ν=1 this is 6.75×10⁻¹² eV⁵. A **static box** reaches the inherited reference energy density 9.7125×10⁻¹² eV⁴ in 9.46×10⁻¹⁶ s. A constant-rate box with no losses over 4.35×10¹⁷ s requires ν≤2.18×10⁻³³ to stay within that budget. This comparison is deliberately severe. It assumes the white-noise law down to the stated times, a spatial cutoff in a chosen rest frame, no expansion, no cooling and an external energy supply. It is neither a cosmological limit nor consistent closed gravitational dynamics without compensating stress. Q regulates the field modes receiving the kicks, not a tensor propagation speed. The classical star and cosmology calculations turn this monitor off.

**Counterexamples.** Hold the physical Jordan four-volume fixed in each branch and r per such cell is constant. The detector then carries no information about this conformal variable and the corresponding heating term vanishes. A global detector need only affect the spatial zero mode at first order. Finite bandwidth, baths with dissipation, unrecorded classical sprinkling or an instrument that changes the state on detection require a new computation. Even perfect recording efficiency cannot select the physical reference cells. These distinctions are why a law relating record information to backreaction needs more than a choice of density.
