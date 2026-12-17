# Can a light axial charge remove the reversal?

[Protocol](plan.md) · [Kernel](kernel.py) · [Numerical results](kernel.log) · [Interval calculation](interval.py) · [Enclosures](interval.log) · [Lean](Kernel.lean)

**Yes, given rapid microscopic equilibration and no prepared axial charge.** For the original L=1 test from 8 to 4 GeV the gain in signed displacement for the positive sign is in (3,3.1), while that for the negative sign is in (0,.03). These bounds allow arbitrary nonnegative bare diffusion in the screened static response below. An initial axial density costing less than one trillionth of the bath energy can reverse the final ranking again. Such a density is enormously larger than a thermal fluctuation over that volume.

## Flux and stored free energy

Keep the [previous calibration](../../LAW-0259/dynamics.md), v=1180484.28888 GeV, f²=.938272 M and canonical ψ,ϕ. Write ω=d(ψ+D)/dt, D=s·.005 K(ϕ), K=1−(cos 7ϕ+cos 8ϕ)/2. Split off the equilibrium topological potential already in the action. Model the residual dissipative flux and axial densities at fixed temperature in a physical volume V by

    Q = Ξ (ω−2Σμᵢ) + ξ,      Ξ=κ T³/2,
    dnᵢ/dt = 2Q − λᵢ nᵢ + ηᵢ,      nᵢ=Xᵢ μᵢ.

The anomaly changes each Dirac axial charge by two per transition. Opposite overall definitions of axial charge and chemical potential give the same screening. The free energy density in the charges is Σ nᵢ²/(2Xᵢ). The coherent fields lose Qω per time per volume. Without noise their combined energy derivative from these interactions is −Ξ(ω−2Σμᵢ)²−ΣλᵢXᵢμᵢ². This amount heats the bath with opposite sign. A single field may gain energy. At ω fixed, the homogeneous difference of two solutions loses charge free energy at least as fast as exp(−2 min λᵢ t) for constant parameters. The model neglects spatial diffusion at zero wave number, expansion over a relaxation time, spectator charges, weak reactions, nonlinear feedback and chemical gradients.

Take the free massless susceptibility Xᵢ=N_c T²/3=T². Use mᵢ=(.0022,.0047,.093) GeV as fixed illustrative quark masses and λᵢ=c mᵢ²/T. See [fermionic screening, Eqs. 3.1–3.5](https://arxiv.org/pdf/2312.13739) for the one-charge mechanism and mass scaling. The coefficient c absorbs couplings and rate conventions. Neither c nor κ is a measured 4–8 GeV plasma function here. Additional fast charge-violating reactions can change this result.

Elimination at real frequency ν with time dependence exp(iνt) gives the retarded admittance

    G(ν) = [1/Ξ + Σ 4/(Xᵢ(λᵢ+iν))]⁻¹.
    0 ≤ G(0) ≤ Xᵤλᵤ/4 = c T mᵤ²/4.

One exactly conserved charge removes the DC drag. Instantaneous charge erasure gives back Ξ. For positive λ the relative change |G(ν)/G(0)−1| is at most δ/(1−δ) with δ=|ν|/min λᵢ<1. Bound the change of each inverse-admittance term by δ times its zero-frequency value and use the triangle inequality. At c=.01 and |ν|≤12H the 8 GeV central value of δ is below 1.56×10⁻⁷. This is a frozen-coefficient check. The interval result uses the zero-frequency approximation, without bounding all nonstationary errors.

Choose independent white noises with two-sided spectra 2TΞ/V and 2TλᵢXᵢ/V for ξ and ηᵢ. The **same** ξ enters every density equation via Q. The flux noise after elimination is G[ξ/Ξ−Σ2ηᵢ/(Xᵢ(λᵢ+iν))]. Its spectrum is (2T/V)|G|² Re(1/G)=(2T/V)Re G. Omitting the independent flip noises loses this relation. A discriminating plasma calculation would impose an oscillating source and measure both quadratures and the spontaneous flux spectrum. At 8 GeV, κ=.01 and c=1 the predicted 2G/T³ goes from 3.1002×10⁻⁸ at zero to (3.348+2.575 i)×10⁻⁸ at ν=λᵤ. A frequency-independent drag matched at zero misses the imaginary part. Z3 also separates two one-charge kernels with Ξ=1, λ=4/X=1 or 2 and identical DC response by their real parts at ν=1, .6 and 9/17 in common units. No experimental sensitivity to these response coefficients is assumed.

## Transfer including the noise test

Use N=ln a_FLRW and the inherited three EOS splines. At zero wave number, normalize p=ϕ/(2.61716×10⁻⁶). Use initial (p,p′)=(1,0), ψ=−atan2(Y,a+b) on the tracking solution, Y=ε(ρ−3P), b=.0755⁴, a=b/[1+(T/.155)⁸], R²=(a+b)²+Y². Then

    p″ = s m p − g p′,       g=1+(ρ−3P)/(2ρ),
    m=.2825 [aY/R − G(0) Hψ′]/(v H)².

The diagonal damping vanishes at alignment. The cross torque causes the second term. For c≤10, one light species bounds the ratio of that term to the first by .0417 throughout. The linear transfer of both initial displacement and initial slope gives the following central numerical controls.

| c at κ=.01 | 2G(0)/T³ at 8 GeV | p₊ at 4 GeV | p₋ at 4 GeV |
|---|---:|---:|---:|
| 0 static limit | 0 | 3.05546 | .02292 |
| .01 | 3.10×10⁻¹⁰ | 3.05546 | .02292 |
| 1 | 3.10×10⁻⁸ | 3.05522 | .02295 |
| 10 | 3.10×10⁻⁷ | 3.05310 | .02324 |
| 10⁵ stress | .00237 | −2.752 | 7.941 |
| ∞ bare control | .01 | 2.496 | 152.36 |

The unscreened control recovers the earlier reversal. DOP853 refinement at relative tolerances 10⁻⁸ and 10⁻¹⁰ passes the 10⁻⁵ absolute matrix gate. The independent Arb propagation adapts the parent's eighth-order ordered-integral enclosure, bounding m on every subcell with G anywhere between zero and the one-species cap. Each interval matrix product includes all time orderings. With r the cell width times an infinity-norm upper bound, exp(r) r⁹/9! bounds the tail relative to the initial norm. The last partial cell encloses crossing T=4. Binary spline coefficients are fixed inputs. The 192-bit runs with four subcells give the stated open bounds. A 128-bit coarser control is logged. Interpolation bias and transport model uncertainty are outside the proof.

For a local average of volume H⁻³ the DC white flux adds ±η p dW_N to dp′, η=.2825√(2TG)/v²≤8×10⁻¹⁵. There is no Itô drift correction since the noise changes velocity and depends on position. It cannot seed a perfectly aligned mode by itself. With S=p²+(p′/12)², |m|≤144 and g>0 give deterministic S′≤24 S. Itô adds at most η² S/144 in expectation. Apply the same inequality directly to the deviation driven by ηp. Its expected squared displacement is ≤exp(24N)[exp(N max η²/144)−1]. For N<.72 the RMS is below 4×10⁻¹². This tests a prescribed homogeneous tracking drive and a time-dependent averaging volume. It omits stochastic motion of ψ, colored high-frequency noise, transport between cells and finite-wavelength seeds.

## The unrecorded initial condition

At 8 GeV deposit nᵤ=δ T³ in excess of the established response with other densities unchanged. During its brief relaxation hold the field positions, background and speed drive fixed to leading order. Integration of the charge equations gives ∫δQ dt=−2G(0)nᵤ/(T²λᵤ). For c=1 and bare κ=.01 a separate matrix exponential reproduces the impulse per density −.409948. Over 40/λᵤ the expansion is about 5.2×10⁻⁹ in N. The induced δψ′=−∫δQ dt/(f²H) is retained as a diagnostic. Its feedback on the subsequent tracking approximation is omitted. The light mode receives p′=s·541137 δ. Numerical transfer gives |p₋|>|p₊| for δ between −4.989×10⁻⁶ and −4.154×10⁻⁶ approximately. At the midpoint p₊=−.02354, p₋=.28092, δψ′≈−5.34×10⁻⁶. This reversal mainly suppresses the positive solution. It does not restore the bare 152-fold growth.

The pulse stores 3.89×10⁻¹³ of radiation energy yet exceeds the Hubble-volume equilibrium RMS √(T Xᵤ/V) by 1.48×10²⁰. A coherent preparation or source with the required timing is extra information. Even an earlier washed-out charge could have changed the incoming field velocity. Axial number here is not baryon number. No baryogenesis or relic inference follows.

Replay via bash screen/replay.sh with optional --skip-lean. Thirteen Lean implications, five Z3 exclusions and three witnesses. The original bath helper with incorrect relative paths is retained as bath.original under its frozen digest. Only the import and working paths were corrected before scoring. No new empirical likelihood. Times and lengths require expansion, temperatures, calibrated fields and volume. The gain ratio survives unit changes. A fundamental metric with equal record statistics remains allowed.
