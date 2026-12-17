# Can the anomaly measure its own relaxation?

**Yes for a ratio of rates in a specified stochastic model.** Two thinnings of a reference event stream distinguish exchange from relaxation and per-gate readout disturbance. A local hidden reservoir gives exactly the same records as the remote cell. More strikingly, two oppositely driven reactions dissipate heat while all unlabelled records, even with timestamps, match equilibrium at a slightly different rate.

[Design](plan.md) · [Exploratory test](extra.md) · [Arithmetic](clock.py) · [Results](results.log) · [Lean](Winding.lean) · [Axioms](Winding.log)

## A discrete model of the same thermal response

This internal adversarial calculation uses the parent equilibrium law for one winding density n at fixed T. Choose N slots of charge σ/2, σ=±1, in a volume V with N/4=χTV. A flip carries one signed winding, ΔQ=−σ. Write γ=Γ_diff/(2χT) and take the flip rate (γ/2) exp[−σ u/(2T)] for drive u=φ̇/f. Detailed balance gives the forward/reverse ratio exp(uΔQ/T). At zero drive each sign is independently fair. The stationary variance of total charge is N/4. The initial jump variance rate is Nγ/2=VΓ_diff. At small u the mean density obeys

    d⟨n⟩/dt = −γ cosh(u/2T) ⟨n⟩ + Nγ sinh(u/2T)/(2V)
             ≈ −γ ⟨n⟩ + Γ_diff u/(2T).

Thus the chemical noise and response share a normalization. The slots supply one reversible realization of the linear susceptibility and short-time variance. A saturating two-state process and readable slots are extra assumptions. This is no derivation that individual Standard Model windings can be tagged.

Take two cells A and B with matched slots. Exchange each matched pair at a Poisson rate κ, conserving their sum. At zero bias each pair retains the uniform product law. The generator acts on their signs as −γA+κ(B−A) and −γB+κ(A−B). It damps sum and difference with eigenvalues γ and γ+2κ. A single A sign at equilibrium therefore has correlation [exp(−γt)+exp(−(γ+2κ)t)]/2. Labelled exchange paths never enter the readout.

## Recovering rates from event order

Trigger from equilibrium flips in four separate reference slots with no swaps. The total event rate is 2γ for a matched reference. Independent thinning at 1/2 and 1/4 gives retained rates ν and ν/2. Allow ν unknown. A common release marker arms an A-sign memory. The kth retained event requests the other reading, with k=0 a duplicate simultaneous channel. Neither register receives simulator times. The kth-arrival time at rate ν has mean k/ν and variance k/ν². Averaging exp(−λt) over the k independent exponential waits yields (1+λ/ν)^(−k). This is a count estimate of a duration distribution. No single sequence fixes elapsed proper time.

Each reading independently erases with probability .2, returning 0, or gives the sign with conditional error .05. Permit independent sign flips of the stored bit at each accepted gate with mean retention d. The product of the two outputs has expectation at thinning index j=1,2 and lag k=0,1,2

    C_jk = c (u_j^k+v_j^k)/2,    c=[.8(1−2·.05)]²,
    u_j=d/(1+jγ/ν),             v_j=d/[1+j(γ+2κ)/ν].

The readout assumes d>0, matched loss and unbiased erasure. Every trial contributes, including blanks. Write h=C_j1/C_j0. The ordered roots are h±√(C_j2/C_j0−h²). With p_j=1/u_j and q_j=1/v_j, the population inversion is

    d=1/(2p₁−p₂),    γ/ν=d(p₂−p₁),    κ/γ=[(q₂−q₁)/(p₂−p₁)−1]/2.

At one thinning d=.8, γ/ν=κ/ν=1 gives u=.4 and v=.2, exactly as d=1, γ/ν=1.5 and κ/ν=1.25. The alias concerns an uncalibrated reference. Since the two binary signs are unbiased, their correlation and common erasure law fix the full pair distribution. The second thinning removes this alias.

**Cost, synthetic.** Compare κ=0 with κ=γ at ν=γ for d=1 or .8. Declare exchange when C₁₀ C₁₂−C₁₁²>.001 using the estimated moments. Its population value is c²(u₁−v₁)²/4. Use n=5,672,061,469 independent preparations per mean, six means. Each product lies in [−1,1], so the chance of any mean error exceeding ε=.00005 is at most 12 exp(−nε²/2)<.01 by Hoeffding and union. On this simultaneous event [Arb](results.log) separates both cases and the nonzero-signal estimate of κ/γ is within .070 of unity. The estimate of γ/ν is within .041. Trials total 34,032,368,814 with 102,097,106,442 expected raw reference flips. This conservative sufficient budget assumes independent fresh baths, sensors, gate logic, storage, recycling and read pulses. Stopping after k accepted events takes unbounded physical time but terminates almost surely at positive rate. A dead reference is unresolved. There is no finite physical deadline or measured detector likelihood.

## What remains ambiguous

* Multiplying every rate by the same factor preserves the full order law. Continuous memory decorrelation exp(−λt) also makes γ and λ appear only through γ+λ for an independently calibrated gate stream. For example γ=λ=.5 and γ=1, λ=0 coincide at fixed κ=1. A trusted identical reference rate constrains this rival.
* If a supplied diffusion discretization gives κ=D/L², the recovered ratio yields L/√(D/γ)=√(γ/κ). With shared D and κ the positive length is unique. Replacing L by 2L and D by 4D leaves the instrument unchanged. A hidden local species B exchanging with A at rate κ gives the identical generator with no path to B at all. An independently resolved transport channel is necessary. Instantaneous Markov exchange is a coarse approximation, not a causal relativistic signal. Both a fundamental metric and nonspatial internal dynamics survive the records.
* For a thermal calibration only, use χ=4T²/79 and [symmetric-phase diffusion](https://arxiv.org/abs/1404.3565) Γ_diff/T⁴=(18±3)α_W⁵ with [equilibrated spectator convention, Eq. 2.4](https://arxiv.org/abs/1709.07834). At T=200 GeV and α_W=1/30, γ⁻¹≈4.50×10⁻²² s. Varying only 18→15,21 gives 3.86–5.40×10⁻²² s. For the parent α_W=.0335 the central value is 4.39×10⁻²² s. Inserting D=1/T illustratively at 1/30 gives .365 fm. These conversions use supplied T, ℏ and c. The lattice coefficient has about 17% relative uncertainty, above a 10% duration target even at fixed coupling. No microscopic clock sensitivity at these frequencies is established.

## Exploratory channel test

Take two reaction labels ℓ=±1 with rates (γ/4) exp[ℓ ΔQ b/2], b=u/T=.1. Marginalizing ℓ gives a fair sign-flip generator with γ′=γ cosh(.05). A single equilibrium reaction with this rate has the same unmarked sample paths and count correlations. The 0.125% rate shift is far inside the lattice uncertainty. Yet the bath entropy per reaction in units of k_B is b⟨ℓ ΔQ⟩=b tanh(b/2)=.004996 in the driven system and zero in the equilibrium one. The external source supplies this work. The equilibrium Markov description of the observed sign alone misses it.

Measure ℓ ΔQ at an identified reaction, with .2 chance of losing the entire mark and conditional .05 misclassification of its sign. The unconditional mean is .03597 against zero. A midpoint threshold and Hoeffding give ≤1% error in each direction for 28,475 independent trials. Only reaction events enter this test, excluding exchange. A physical channel discriminator and calibration of sign asymmetries are additional requirements. Blindly recording more unmarked signs cannot separate the models.

**Verification.** Lean checks seven algebraic lemmas including fluctuation normalization, ordered moments, calibration and scale ambiguity. Three Z3 exclusions and four witnesses test the specified nuisance models. An independent rational four-state generator resolvent reproduces 30 expectations exactly. Arb checks the resource inequalities and conditional conversions. The stochastic closure and probability inequalities are analytic. Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent dependencies.
