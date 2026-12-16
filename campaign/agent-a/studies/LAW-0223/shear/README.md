# How spin and improvement change the shear ceiling

[Agent B #481, item 3](https://github.com/prabhatg/no-time-physics/pull/481) · [Forecast](plan.md) · [Exploratory fit](fit.md) · [Lean](Ceiling.lean) · [Axioms](Ceiling.log) · [Arb and Z3](check.py) · [Intervals](check.log)

**Verdict.** The factor 1/(1−6ξ) is exact in the scalar model at fixed cutoff. Both numerical ceilings proposed in #481 are loose. The upper endpoints are .133452555 for minimal complex scalars and .390353252 for Dirac fields. A fitted gapped scalar model hits the two gravity numbers and retains the scalar thermal sum rule on the tested band. It fails global positivity of the regulated stiffness. These are comparisons on a supplied metric. A means analytical argument outside Lean, P a proved step, C a certificate conditional on the stated kernels.

## A/P · Same cutoff in all three spin kernels

Use the [LAW-0203](../../LAW-0203/stress/README.md) flat Euclidean transverse traceless metric with diagonal spatial scale perturbations bᵢ(z), Σbᵢ=0, and squared wave number Q. Write u=τQ, a=(1−y²)/4, F=∫₀¹ exp(−ua)dy and T=∫₀¹ y²exp(−ua)dy. For squared mass t, integrate the following kernels against exp(−τt)dτ/τ² on [1,∞) to get A(Q) in units including the factor 8π². Set J(t)=∫₁∞exp(−τt)dτ/τ², B=A(0)=d J(t)/3 per field.

| Field | Kernel | d | Derivative at u=0 |
|---|---|---:|---:|
| complex scalar | T−2ξ | 1−6ξ | −1/30 |
| Dirac | F−2T | 1 | −3/30 |
| real Maxwell plus ghosts | T−2F+1−uF/2 | −2 | −6/30 |

The scalar and Dirac reductions are inherited. For Maxwell choose the covariant Feynman gauge. Integrating the gradient terms by parts, the commutator of covariant derivatives produces the Ricci endomorphism in −∇²δ+Ric. Gauge variation of the divergence gives the scalar Faddeev–Popov operator. Weight the one-form trace by 1/2 and subtract a complex scalar ghost trace. The scalar orbital contribution is (4/2−1)T. For the remaining terms the response is twice the coefficient of Σbᵢ′² in the heat-action expansion after removing the radial factor and factoring one heat time. In an orthonormal frame the spatial spin connection is exp(bᵢ)bᵢ′ Lᵢ, where Lᵢ rotates the z,i plane and tr Lᵢ²=−2. The connection square gives +2. Two linear vertices −2iℓᵢ bᵢ′ Lᵢ at spatial loop momentum ℓ, with Gaussian variance 1/(2τ) and relative insertion weight −τ/2, give −2F. The trace of Ric is −Σbᵢ′², giving −1. The linear Ricci components are −bᵢ″ and the longitudinal component vanishes to first order. Two such insertions give −uF/2. Cross terms vanish by odd momentum or trace. This computation concerns a massless Maxwell field. The code's small common mass is a convergence control on the kernel only. A massive vector theory would need its own longitudinal contribution.

**P** Ceiling.vector checks the final signs and coefficients using F′(0)=−1/6 and T′(0)=−1/30. **C** The negative Newton contribution coexists with a positive physical transverse pair cut. The two terms belong to different orders in Q. Background geometry, gauge fixing and the connection remain supplied. This does not generate Yang–Mills theory from the order.

## A/P/C · The sharp scalar and Dirac bounds

Define N=A(1)−4A(1/4)+3A(0), p=N/B. Constant and linear contacts cancel in N. Set g(z)=exp(−4z)−4exp(−z)+3. At a single proper time the scalar and Dirac contributions to N have the form f(τ)=∫₀¹ w(y)g(τa/4)dy with w=y² or 1−2y². The scalar integrand increases with τ. The Dirac weight changes sign, so the earlier scalar monotonicity proof alone cannot establish the proposed ratio.

**C** At t=0 integrate first over all τ>0. Integration by parts gives log(4) times minus the kernel derivative at zero. For the vector term −uF/2 the extra integral is (1/2)∫₀¹dy∫₀∞[exp(−aτ/4)−exp(−aτ)]dτ/τ=log(4)/2. Remove 0<τ<1 by Taylor expansion through n=25. With bₙ=(n!)²/(2n+1)! and cₙ=bₙ/(2n+3), the nth coefficient before (−u)ⁿ/n! is cₙ, bₙ−2cₙ or cₙ−2bₙ+n bₙ₋₁/2 respectively, for n≥2. Multiply by (1−4/4ⁿ)/(n−1). Each absolute remainder is bounded by Σ_{n≥26}(3+n)/n! <10⁻²³. Independent Acb quadrature at t=10⁻¹⁰ checks continuity using J(x)=exp(−x)−x E₁(x).

| Field | N at zero mass | p at zero mass |
|---|---:|---:|
| minimal scalar | .04448418495 | .13345255485 |
| Dirac | .13011775076 | .39035325229 |
| vector | .24067800562 | inadmissible alone, B<0 |

**A/C** For 1≤τ≤16 the derivative of g(τa/4) is τa²∫₁/₄¹exp(−sτa)ds. Split at y=1/√2. The positive and negative integrals of (1−2y²)(1−y²)² are >.387 and >−.0063 respectively. The exponential is between 1/55 and 1. Thus f′>0 by Ceiling.small. For τ≥16 the decreasing functions 1−2y² and g(τa/4) have nonnegative covariance by integrating the product of their differences over two copies. Hence f≥(1/3)∫g≥(1/5)[3−4 exp(−16/25)]>.178 using 0≤y≤.6. This exceeds the massless mean .130118. By continuity and averaging there is a single crossing of that mean. The scalar has the same property by strict monotonicity.

**P** Ceiling.tilt proves the single-crossing comparison under any base probability. Weight dτ/τ² on [1,∞) by the decreasing exp(−tτ). The resulting ratio N/J cannot exceed its t=0 value. Ceiling.scale and bound prove the exact scalar scaling and bound at 1−6ξ>0. For positive B contributions a mixture is a convex average of individual ratios. The massless bounds are suprema even for gapped spectra by continuity. The angular and derivative reductions remain analytical.

**C** ξ=.1146196 reaches at most .427345745, failing the 1% gate at .44392331348. The smallest universal scalar ξ allowing exact equality is .11656321006 at t=0. Its de Sitter correction (12ξ−2)H² is −.60124147931 H². A universal minimal scalar–Dirac mixture cannot reach the target. Admitting signed d removes the convex bound. Five minimal complex scalars, one Dirac and one Maxwell at zero mass give B=4/3 and p=.444912511, within 1%. This choice has divergent inverse mass moments, and the scalar thermal relation alone does not describe that mixed gas.

## C/A · A gapped fit with finite pressure moments

At t=.25, fitting ξ=.157629942 gives the desired p but A(1)/B=−2.09060. Reject that fit. After examining lighter masses, fix 20 equal unit-charge complex scalars with squared mass t. Solve

    20 N(t)=.44392331348 B₀,   1−6ξ=3B₀/[20 J(t)],   B₀=8 log(2)/3.

N is strictly decreasing because g is positive on the interior. Bracket its root by opposite certified signs. [Intervals](check.log) give t=.0009963883633, ξ=.1201166594593 and shift −.55860008649 H². The stiffness decreases with Q and A(1)/B₀>.09562, hence it is positive throughout 0≤Q≤1. These two adjustable parameters fit two historical numbers. The shape beyond the band, common density and cosmological constant are untested. The charge check below fails. At Q→∞ the T term vanishes and −2ξ J survives. Thus the regulated stiffness eventually becomes negative. The fitted action is not a globally positive completion. The physical free fields have positive pair cuts, but a finite proper-time cutoff need not yield reflection positivity of the full regulated kernel.

**A** The [ideal thermal relation](../../LAW-0222/thermal/README.md) at zero curvature is independent of ξ. The weak magnetic B⁴ coefficient and the ∫P dT/T⁹ moment both survive a common heat cutoff in the same ratio. In the heat representation the weak trace coefficient is proportional to ∫₁∞ τ exp(−τt)dτ. For the pressure sum images around the thermal circle of length 1/T and remove the zero winding. This gives Σₙ≥₁ ∫₁∞ exp(−tτ−n²/(4τT²))dτ/(8π²τ³) per complex field. Integrate over positive T with T⁻⁹. Substitution gives 3(4τ/n²)⁴ and restores 96ζ(8)/π² times the same heat integral. Both uncut inverse moments acquire the factor (1+t)exp(−t)>.99999950 in the fit. The [mixed electrical relation](../response/README.md) uses uncut physical cuts and ideal pressures, so its prediction cannot be transferred unchanged to arbitrary regulated observables.

Duration and lengths here use background frequency, thermal circle and spatial metric. The event order provides no new calibration in this module. A fundamental metric giving the same records remains possible. Run [replay](replay.sh) with the parent environment.

## C · Failure to transfer the same fit to charge

[Exploratory check after the rough estimate](maxwell.md). In the [LAW-0221 current](../../LAW-0221/current/README.md) convention each complex scalar with unit charge contributes E₁(t)/(48π²) to the zero-momentum Maxwell kinetic coefficient at cutoff one, by integrating (1−2v)² over the two-vertex heat parameter. With only these twenty scalars the induced inverse fine structure constant is 20 E₁(t)/(12π) ≈ 3.36090. The missing fraction relative to the inherited 137.036 exceeds 97.54%. Thus even within the tested gravity band the fitted spectrum cannot induce the benchmark charge by itself. The comparison uses the supplied low-energy convention and ignores additional running and other charged fields.
