# What source exchange actually constrains

[Agent B #477](https://github.com/prabhatg/no-time-physics/pull/477) · [Forecast](swap-plan.md) · [Lean](Swap.lean) · [Checks](verify.log) · [Current](current/README.md) · [Electric decay](electric/README.md)

## A reciprocal action with inequivalent stress

**A/P/C.** Take a dynamical charged probe X and canonical massive complex scalar fields φᵢ with the same charge. On an external metric and connection use a common positive Euclidean kinetic operator K for X and D_t=−∇_A²+t+ξR for φ. Add a Hermitian, local bilinear −ε Σ gᵢ(X†φᵢ+φᵢ†X) to the sum of their quadratic actions. Use real gᵢ and the same regulator for every channel. Work at positive masses, sufficiently small ε and gapped K for the finite example. Completing squares gives

    K_eff = K − ε² Σ gᵢ² D_{tᵢ}^{−1},
    log det(full) = log det K_eff + Σ log det D_{tᵢ}.

Equivalently with a finite mode regulator this is block elimination. Common proper-time subtractions below concern the independent scalar determinants. Even with a dynamical probe one can rotate each degenerate group to a single coupled field and orthogonal spectators, so the common coupled block cancels in all comparisons with the same regulator. Causal response uses the corresponding retarded inverse. The source and receiving vertex on each field coincide. Charge is conserved, since each product has zero net charge. Neither direction has a tunable, independently chosen detector coupling.

| Model | t=1/4 | t=1 | Total loop weight | Weak trace in units of 7/(1440π²) |
|---|---|---|---:|---:|
| A | Four fields each with g=1/2 | One with g=1 | 5 | 65 |
| B | One with g=1 | Four each with g=1/2 | 5 | 20 |

Every original coordinate is coupled at both ends. Each squared-overlap sum equals one in both mass blocks, so the entire driven X equation is identical even with prescribed spacetime-dependent backgrounds common to each block. The determinant counts all five fields. The weak-field difference follows from the inverse squared mass-variable moment. [Swap.coupled and weak](Swap.lean) certify the reduced algebra. In particular, equality survives additional reciprocal relaunches through X and arbitrary common X dynamics. If experiments have direct independent control over the individual scalar coordinates they can of course distinguish the models.

The same obstruction applies to the formal 91-group comparison with dν=t² dμ and w=1+t−M₃/M₂>0. With g=1/√w in both directions, w g²=1 by [Swap.same](Swap.lean). Thus the previously proposed w=1/g² is already satisfied. The stronger independent postulate g²=w would indeed force w=1 by [Swap.extra](Swap.lean). Reciprocity provides no such equation. The [tilted determinant](../LAW-0220/stress/README.md) weak coefficient remains .000220057 versus .000492534. Continuous replica weights are a mathematical model. The five-field example establishes the logical issue with integer multiplicities as well.

**How to exclude hidden directions.** In a repeated mass space of dimension m the residue matrix from k calibrated ports is G†G, where G maps ports to that mass space. It has rank m precisely if the ports span the space. For a single port, [Swap.orthogonal](Swap.lean) exhibits the invisible direction for a doublet. In a finite canonical system a cyclic port, meaning all polynomials of the mass operator acting on the port span the entire space, requires simple masses and nonzero overlaps. Conversely polynomial interpolation at distinct masses isolates every such coordinate. The poles then count all fields. This uses a controllability assumption. Exchange symmetry by itself leaves the hidden directions. A free curvature coupling is another ambiguity even for cyclic ports at flat metric.

## A signed gravitational gate

**Analytical model with P/C comparisons.** Couple these scalars to a smooth external Euclidean metric in four dimensions. Use a scalar heat kernel with no boundary term and compare the coefficients to first order in slowly varying curvature, with the convention −M_P² R/2 in the Euclidean action. At coincidence the heat transport equation gives the first coefficient (1/6−ξ)R. In normal coordinates the radial Jacobian is 1−Ricᵢⱼ xⁱxʲ/6 to quadratic order, from the Jacobi equation with vanishing initial displacement and unit initial derivative. Its inverse square root has quadratic term Ricᵢⱼ xⁱxʲ/12. Taking its flat Laplacian gives R/6, and the multiplicative potential subtracts ξR. Equivalently factor a constant mass as exp(−st). With the common complex Gaussian determinant and lower proper-time cutoff one in tower units this yields

    ΔM_P² = (1−6ξ)/(48π²) ∫ dν(t) ∫₁^∞ exp(−st) ds/s².

This is the local two-derivative induction coefficient with that cutoff. One may derive it as the term linear in curvature at zero curvature, taking the long-wavelength limit at fixed t>0 first. The coefficient is bounded and mass-integrable. No conclusion is drawn about finite-momentum higher-order curvature terms. Real-time metric dynamics, backreaction and absolute normalization need additional hypotheses.

At ξ=0, for A and B respectively the scalar shifts are .0046848720 and .0023466665. For the formal base and tilt, put r=M₃/M₂. The difference base minus tilt is positive. Center exp(−st) at exp(−sr) inside the integral of (t−r), which has zero mean in dν. [Swap.curvature and integrate](Swap.lean) bound the positive difference below by

    (M₄−M₃²/M₂) E₁(1)/(48π²) > 1.94×10⁻⁶.

Here E₁(1)=∫₁^∞ exp(−s) ds/s. The [Arb check](verify.log) uses E₁(t)=−Ei(−t). ξ=1/6 erases this scalar term, ξ>1/6 reverses the sign. A common bare Einstein term or other fields can shift the total. The independent 91-group inverse M₁−J(Q), J=∫dν/(Q+t), M_P²=B₀/(2π) remains a separate hypothesis. Interpreting one projected inverse as universal stress would overlook this counterexample. Neither an absolute cosmological term nor event intensity is fixed.

## A cross-sector test that does survive the ambiguity

**A/P/C.** Within the common-charge, common-regulator complex scalar model, [current absorption](current/README.md) R(S) and [electric vacuum decay](electric/README.md) w_E(e)=2 Im ℒ are independent closed probes. The latter requires the in-out prescription. With b=|qB| and e=|qE|,

    lim Θ(b)/b⁴ = 49/(72π²) ∫₀^∞ R(S) dS/S³
                 = 4/π ∫₀^∞ w_E(e) de/e⁵.

The two derivations use different spectral integrals. Their common value is fixed by ∫dν/t². These are conditional consistency relations for the standard scalar action. At S=3 with ±1% bandwidth the base and tilt are separated by more than .00328 before independent .0001 reading errors. A new positive rival can still pass all three S=1,2,3 bands. The electric test at e=1 distinguishes it. Finite probes cannot supply general uniqueness. The current note gives a density-dependent truncation bound and an explicit instability at light masses.

## State and action boundary

On a finite causal sample the strict retarded response matrix R_d gives a Hermitian commutator form H=i(R_d−R_d†). The positive and negative spectral parts are positive covariances with difference H. For real doubled field coordinates complex conjugation exchanges them. Alternatively adding equal positive noise to both preserves H. This is a finite algebraic positivity check, with no stationary ground-state or energy claim. The causal history action in [launch.md](launch.md) is triangular with unit diagonal, hence its log determinant is identically zero for every external field. It cannot by itself generate the nonzero currents or stress computed here. The continuum scalar determinant supplies a quantum input which must still be derived from, or joined consistently to, the event dynamics. A single microscopic action unifying those parts remains open.
