# Independent source test · What a laboratory lapse can determine

[Forecast](lab-forecast.md) · [Calculation](lab.py) · [Results](lab.log)

**Prospective forecast.** A pair of gapped scalar modes could distinguish a coefficient of 1/6 from zero and check whether the same coefficient transfers between two species. Under the specified noise model, 3,000 accepted preparations give a common 95% half-width .00267, about 1.6% of 1/6. A local change in the confining potential can imitate this signal exactly. The experiment measures an effective coupling to a controlled source.

## Source and measurement

[LAW-0398](../LAW-0398/lab.md) tested a written spin grating. Here the extra calibration is a spatially resolved reference clock independent of both matter modes. The field dictionary follows the [0398 scalar audit](../LAW-0398/scalar-audit.md). In units with flat wave speed one, the static line element −N²dt²+dx²+dy²+dz² has scalar curvature −2∇²N/N. A scalar coupled by −ξℛφ²/2 therefore has Hamiltonian contribution −ξ(∇²N)φ². The transverse-uniform response is sufficient to measure this term. A one-dimensional apparatus by itself would not predict the four-dimensional conformal value.

Take two uncoupled relative-phase modes in two pairs of condensates in an optical lattice. Use small phase differences φ and rescaled relative number p, 32 periodic sites of spacing a, and squared gaps B_A=.09 and B_B=.25 in units (c/a)². Choose time unit a/c. For L the positive nearest-neighbor lattice Laplacian, the target energy for species s, up to an overall scale fixing the canonical normalization, is

    2 H_s = Σ_j [ N_j p_j² + (N_j+N_{j+1})(φ_{j+1}−φ_j)²/2
                  + (B_s N_j + 2 ξ_s (LN)_j) φ_j² − 2 F_j φ_j ].

The charging energy sets the p² term and tunneling along the lattice sets the gradient term. Josephson coupling between the partners pins their relative phase, with controllable phase bias supplying a torque F. Both the mass and any spatial dependence of the pinning are measured properties. Deliberately writing the ξ term is a positive control only. [Viermann et al.](https://doi.org/10.1038/s41586-022-05313-9) demonstrate curved effective geometries in a condensate. [Ji et al.](https://doi.org/10.1103/PhysRevLett.129.080402) demonstrate control of a bosonic Josephson coupling's amplitude and phase. Combining the ingredients at the spatial resolution and accuracy below remains a proposal.

1. Survey the lattice spacing. Use a separate oscillator as time reference for the pulse and the flat dispersions ω²=(c/a)²[B_s+4 sin²(k/2)] at dimensionless k. An auxiliary array of localized spectator transitions, whose independently specified response is Ω_ref N_j, maps the actual lapse by Ramsey phase relative to the external oscillator. Check the kinetic and link response separately with momentum kicks and propagating waves. The static force alone is blind to these two clauses. Reject the metric interpretation if they disagree. A common reference that responds through the same unknown filter as the test modes can hide a mismatch, as in the 0068 shared-reference control.
2. Alternate N_j=1±ε cos(qj) with ε=.05. Interleave signs and randomize the order of species and gratings. Calibrate at q=0. Reserve q=π/8 and π/4 for verification, including the second species. Fix the clock, force scale and field normalization before verification. Express q in radians per site. Keep the exact K_q=4 sin²(q/2), since replacing it by q² would bias the second signal by about 5%.
3. Hold φ_j=φ₀ uniform, p=0. The required external force per φ₀ is exactly B_s N_j+2ξ_s(LN)_j in the quadratic model. The gradient term vanishes. Equivalently launch the uniform displacement, F=0, and read the initial negative momentum derivative per φ₀. A potential-only impulse of calibrated duration τ gives −Δp_j/(τφ₀) directly if the charging term can be suppressed without changing the potential during readout. That assumption needs a duration and switching check. Measure the cosine amplitude by projection on cos(qj) divided by its squared norm. Half the signed difference divided by ε gives Y_sq=B_s+2ξ_s K_q. Check linearity by reversing φ₀ and reducing its amplitude. A force hold requiring multiple feedback readings must charge those extra preparations.
4. The grating and lifts of the phase carry external work. Tunneling transfers particle number between partners while conserving the total in the ideal closed pairs. The trap and light provide momentum exchange. These steps use supplied time, distance, phase and feedback, with no autonomous gravity or clock dynamics.

|q|K_q|Y_A at 1/6|Y_B at 1/6|Excess half-difference before dividing by ε|
|---|---:|---:|---:|---:|
|0|0|.090000|.250000|0|
|π/8|.152241|.140747|.300747|.00253735|
|π/4|.585786|.285262|.445262|.00976311|

At zero coupling Y_s is independent of q. The excess is the same absolute response for both species at equal ξ. The code also solves the full static matrix at both signs and checks its minimum eigenvalue. Even at the extremes of the fitted prior, the nominal onsite stiffness is bounded below by .05621 and the gradient term is nonnegative.

## Forecast and failure criteria

The instrument assumptions are design targets, **without** measured hardware errors. Condition on flat gap and canonical normalization calibration. Use 200 independent signed pairs per species and q, 2,400 accepted matter preparations. The per-pair Gaussian rms of the half-difference in force per displacement is .001, before dividing by ε. For an impulse this requires rms .001 τ|φ₀| in the signed momentum contrast. Use 100 reference pairs per q at .02 fractional rms of the grating amplitude per pair, 600 additional reference preparations. Residual fractional source errors after calibration have rms .002 independently across q and are common across species. At 95% independent heralded retention the expected starts are 3,158 rounded up. This excludes apparatus commissioning, timing and linearity checks. Multiple readings per force estimate multiply the cost. Unheralded state-dependent loss or drift invalidates the forecast.

Order the six Y by species and then q. Form four contrasts d=T Y by subtracting the q=0 value for each species. D maps each ξ_s to the two means 2K_q ξ_s. With U the two vertically stacked three-by-three identity matrices and G=T diag(Y) U evaluated at the model mean, the calibrated likelihood is

    d | ξ ~ Normal(D ξ, C(ξ))
    C(ξ) = (.001/.05)² T Tᵀ / 200 + .002² G Gᵀ.

This includes the shared zero-setting noise and reference covariance. Treat B as known from separate flat measurements in the covariance. Its constant mean contribution cancels in d. The design assumes the realized lapse amplitude differs from nominal by a Gaussian fractional residual, an approximation for small reference errors.

Test ξ₀=(1/6,1/6) with the squared residual in C₀⁻¹, C₀=C(ξ₀). Reject above the 95th percentile of χ² with four degrees of freedom. Every contrast is predicted. For a specified rival let δ=D(ξ−ξ₀), u=C₀⁻¹δ/√(δᵀC₀⁻¹δ). Exceeding the square root of the threshold in projection u suffices for rejection. This gives a conservative normal-tail power calculation even though C varies with ξ.

|Signed matter pairs per cell|Fractional reference rms|Pair force rms|Increase of ξ_B sufficient for 90% power|Power lower bound for +1/60 in B|
|---:|---:|---:|---:|---:|
|200|.002|.001|.00808|>.9999|
|50|.002|.001|.01487|.9647|
|200|.010|.001|.01274|.9953|
|200|.002|.003|.02188|.5960|

Under the primary design at ξ₀ the two generalized least-squares estimates have correlation .146, with simultaneous 95% Bonferroni half-widths .00388 and .00419. The common-coefficient estimate has 95% half-width .002665 conditional on universality. Allowing one extra K_q² response for each species raises the standard errors from .00173 and .00187 to .00872 and .00923 and saturates the four contrasts. An additional momentum is needed to test that larger family.

**Penalty.** At the **forecast mean** d=Dξ₀, relative log evidences versus fixed 1/6 are −9224.64 for zero, −5.394 for one shared free ξ and −10.238 for two independent ξ values. Use normalized uniform priors on [−.25,.5] for each free coefficient. Gaussian normalization retains the parameter-dependent determinant. Two split Gauss–Legendre rules agree within 10⁻⁷ log units. These are design sensitivities at one possible data vector. They provide no observed odds and no evidence about the ontology.

**Exploratory error challenge.** Unknown stable additive biases ≤.0005 on each Y (2.5×10⁻⁵ before dividing by the lapse amplitude) can raise the nominal size to .08493. Maximizing the whitened norm over box vertices gives worst noncentrality .65445. Raising the critical value to 10.9716 controls size at .05. The projected lower bound on power for +1/60 in B remains above .9999, minimizing the alternative's projected shift over the same box. This tolerance is a requirement to verify experimentally.

**Exact failure of attribution.** An extra local pinning term λ_s(LN)_j φ_j² in H_s shifts the inferred ξ_s by λ_s. It passes the flat dispersion, spectator timing and both momentum tests identically whenever the sum is held fixed. A common λ also passes the species comparison. Even infinite statistics measure only the sum. Independently characterize the controller response under an alternative way of producing the same lapse before attributing it to a microscopic law. The condensate excitations carry a synthetic metric. There is no map here from their phase mass or its derivatives to the Higgs response to real Ricci curvature.
