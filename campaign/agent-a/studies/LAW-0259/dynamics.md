# A dissipative plasma can reverse the unstable sign

[Plan](plan.md) · [B extension](extension.md) · [Transport protocol](friction.md) · [Checks](certify.log) · [Response threshold](transport.log) · [Numerics](fields.log)

Use two canonical fields vϕ and fψ in the circular reduction of [LAW-0258](../LAW-0258/mechanism.md) in Einstein gravity. Use GeV, ℏ=c_light=1, M=2.435×10¹⁸, v=1180484.28888, f²=.938272 M, ε=f/(√6 M), b=χ=.0755⁴ and a=χ/[1+(T/.155)⁸]. Treat the pressure and potential as a leading local free energy. The scalar stress is a spectator. Use the cold duplicate, ln A=ε sin ψ, trace Y=ε(ρ−3P) and

    D=s d K,    d=.005,    K=1−(cos 7ϕ+cos 8ϕ)/2,     s=±1,
    U=a[1−cos(ψ+L D)]+b[1−cos(ψ+(L−1)D)]+Y sin ψ.

L=1 recovers the parent. L=1/2 gives an exchange test. Each model has canonical kinetic terms in the displayed fields. At equal susceptibilities the latter QCD energy is 2χ[1−cos ψ cos(D/2)] for either sign. The full scalar action in cold matter at this order, including gradients, matches between those two signs. A spin interaction reading the *visible* angle off axis need not match. Substituting a new angular coordinate without also transforming the kinetic and matter terms would give a different theory. Simultaneously reversing the trace charge and ψ is a convention change. Hold the signed axial to scalar calibration fixed.

## What friction can do

Write N=ln a_FLRW, H²=ρ/(3M²), T′=−(4ρ−τ)/ρ_T, τ=ρ−3P, g=3+H′/H=1+τ/(2ρ). The [bath](bath.py) integrates dN/d ln(8/T) by cumulative Simpson and interpolates in N. Inputs and coherent pressure variations follow [the earlier construction](../LAW-0253/dynamics.md). No extra free radiation in this bath. Stress tests hold the initial field state fixed, with the equilibrium angle and tracking velocity recomputed for the chosen medium. The exact thermal state at alignment is ψ₀=−atan2(Y,a+b), R=√[(a+b)²+Y²].

Model absorption by a local Rayleigh function Ξ(ψdot+L D_ϕ ϕdot)²/2 per volume, Ξ=κT³/2. This corresponds to a topological diffusion coefficient κT⁴ in a low-frequency Markov limit. See [frictional misalignment](https://doi.org/10.1007/JHEP01(2023)169), [fermionic screening](https://arxiv.org/abs/2312.13739) and the [lower-temperature lattice calculation](https://arxiv.org/abs/2405.05857). κ is a scan parameter. No empirical transport curve at 4–8 GeV, chemical relaxation or fluctuation noise is assumed. The scalar loses Ξ times the squared visible angular velocity per time. A closed bath must receive that energy, with positive dissipative entropy production divided by T. Expansion and the temperature dependence also exchange work. The numerical bath ignores that small feedback and all spatial stress of the preparation.

For coordinates i=(ψ,ϕ) with inertia I=(f²,v²), J=(1,L D_ϕ),

    qᵢ″+g qᵢ′ + Uᵢ/(Iᵢ H²) + Ξ Jᵢ (J·q′)/(Iᵢ H) = 0.

At ϕ=0, D′ with respect to ϕ vanishes. For a Fourier perturbation p the linear equation in a homogeneous moving ψ is

    p″+g p′ + [ (k/a_FLRW H)² + s·.2825 {(L a+(L−1)b)sin ψ + L Ξ H ψ′}/(v H)² ] p = 0.

Thus **direct angular damping vanishes at alignment but a moving background still exerts a signed torque**. For L=1 on the tracking trajectory κ_crit=2aY/(RHT³ψ₀′). [Arb](transport.py) with independent ±.1% local boxes gives about 9.1×10⁻⁶ at 8 GeV and .085 at 4 GeV. This variation makes timing decisive. Dissipation is positive for either growing sign. The energy comes from the coupled system. At L=1/2 and κ=0 the coefficient changes sign relative to L=1 because a<b. The large b term gives |m|/H≈2.64×10⁶ at 8 GeV. This extreme rival would itself change the earlier evolution. Comparing common initial data is a local test.

## Growth over the disputed window

At L=1, κ=0, on ψ₀, |m|/H varies from .527 at 8 GeV through about 1.8 at 6 to 11.04 at 4. The estimate in [#555](https://github.com/prabhatg/no-time-physics/pull/555) held the mass at its 6 GeV value. For the three bath splines, ∫|m|dt lies inside **[2.416,2.424]**. The actual signed displacement gain at zero wave number and zero initial velocity lies inside **[3.04,3.07]** for s=+ and **[.013,.027]** for s=−. The first is about 1.12 e-folds in amplitude. The latter can pass through zero, so it is not a bound on total energy.

[Interval calculation](certify.py). Treat the generated binary64 cubic coefficients as exact fixed inputs, one-sided at knots. Enclose each polynomial by Horner arithmetic on four subcells. Enclose the solution of z′=A(N)z with rows (0,1),(s |m/H|²,−g). A cell box contains every A in each ordered integral. Apply it iteratively to the starting vector with factors h/j through order eight. Add an infinity-norm tail exp(r) r⁹ ‖z_in‖∞/9!, r=h sup‖A‖∞. On the last step monotone T brackets 4 and the step length ranges from zero to h. This certifies the linear, adiabatic, zero-mode result conditional on those splines. It excludes interpolation bias from its error budget. It does not validate QCD or the nonlinear solutions. The coarser run uses 128 bits, the reported bounds 192.

[Reduced dynamics](growth.py) and [records](growth.log) use DOP853. Start at 8 GeV with ϕ=2.61716×10⁻⁶ and ϕ′=0, an inherited pivot amplitude used as a probe. Stop at |ϕ|=.001 or 1 GeV. For homogeneous tests retain the nonlinear force at instantaneous ψ equilibrium and neglect the induced kinetic corrections. For nonzero k use only the linear mode until the gate. The positive sign crosses at 3.077818 GeV, moving to 2.899 and 3.349 with tenfold seed variations, or 3.07757–3.07807 across bath choices. The k/(aH)₈=10 and 100 linear probes cross at 2.652 and 1.619. Zero stays zero. The negative controls do not cross. Adding purely diagonal Γ/H=100 delays the positive crossing to 2.539. Refinement halves the step cap and tightens relative and absolute tolerances eightfold.

[Independent full-field integration](fields.cpp) on the same [cooling coefficients](fields.py) retains both kinetic terms, starts ψ and ψ′ at the aligned tracking values and uses RK4 with 12 and 24 steps per inverse high frequency on 4000 Hermite intervals down to 3 GeV. No coordinate reset. Crossings use linear interpolation. The midpoint test stops at ΔN≈10⁻⁵ or the gate. Zeros in the 4 GeV column there mean unreached. Maximum sampled kinetic fraction below 3×10⁻¹⁹. The small reported lag compares with the aligned reference.

| L | κ | ϕ at 4 GeV, positive | ϕ at 4 GeV, negative | First gate before 3 GeV |
|---|---:|---:|---:|---|
|1|0|8.00×10⁻⁶|6.00×10⁻⁸|positive at 3.07782|
|1|.0001|6.57×10⁻⁶|2.51×10⁻⁷|positive at 3.05959|
|1|.001|−2.96×10⁻⁶|2.88×10⁻⁶|neither by cutoff|
|1|.01|6.53×10⁻⁶|3.99×10⁻⁴|positive at 3.05110|
|.5|0|unreached|unreached|negative at ΔN=2.51×10⁻⁶|

The negative sign at κ=.01 grows to about 152 times its initial amplitude by 4 GeV. That flips the ordering even though the positive sign eventually passes the gate first. Neither the sign of an equilibrium curvature nor a scalar drag coefficient suffices to infer the final state.

## What the preheating records permit

[Snapshots](snapshot.py) reproduce the two parent 216² runs through z=1100 and Fourier transform the angular velocity weighted by radius. [Terminal records](snapshot.log) give angular energy fractions .5120 and .5141. Only about one part per million of that kinetic spectrum is in its constant bin. The weighted velocity is not a conserved charge. The lowest nonzero wave number, .1078 GeV at release, exceeds H₈ by 1.37×10¹¹ even if stretched by 10⁴. In the zero-drag window k/(aH) grows while the instability only reaches 11.04. A local evolution cannot deduce independent long-wave initial conditions from a periodic tile, or assemble coherent correlations beyond its causal domain. Linear propagation of these resolved short waves misses the instability band. Scattering, pre-existing coherence, moving strings and inverse transfer are open.

For an intentionally different continuation, sample one site per 16×16 tile index, discard velocities and make each orientation a uniform patch at 8 GeV. Each patch file contains initial, positive and negative angles in radians. At 4 GeV for seeds 274 and 275 the medians of absolute wrapped angle are .944 and .923 for positive, .860 and .854 for negative. Paired angular rms differences .119 and .128 drop to .018 and .019 with diagonal Γ/H=100. The earlier snapshot mesh gate failed. These distributions condition on extra dissipation and spatial coherence. Their difference is not an observational detection or a prediction of wall attachment. No cosmic network or cold yield is inferred.
