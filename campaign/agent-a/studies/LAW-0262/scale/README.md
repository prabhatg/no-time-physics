# What sets the radial minimum?

**The equality f²=M mₚ remains a hypothesis.** A local square can implement it. Making its QCD input dynamical destroys the inflationary mass in the model below. One common four-form supplies a different route to a stationary point, but it cannot by itself give both the radial and angular masses. For a specified partial sharing model, the short-range force constrains how much of the radial curvature can have this common origin.

[Initial protocol](plan.md) · [Flux extension](flux.md) · [Partial sharing](cap.md) · [Lean](Scale.lean) · [Axioms](Scale.log) · [Solver and intervals](locks.py) · [Output](locks.log)

## A movable mass scale

Assume canonical radial field r and a real canonical mass-setting field s on the positive branch. Use natural units in GeV. The local effective potential is

    V = g² (s² − r⁴/M²)² + μ² [s − P(r)]² / 2.

P(r) parameterizes the local preferred strong scale in proton mass units, with P(f)=P=.938272 from calibration. This supposes that a QCD-derived quantity can be represented by one independent field with stiffness μ². QCD itself has not supplied this field. Set M=2.435×10¹⁸ and G=1555848.307 as in the [previous single-sector fit](../../LAW-0261/single/README.md). Ignore its small tilt and retain the leading plateau and radial mass. Holding s=P gives g=G²/P² and V=G⁴(1−r⁴/f⁴)². At a simultaneous positive zero the two squares give f²=M P(f) even when s moves. The question is whether this mechanism preserves its own physics.

Writing A²s² in place of s² with A positive leaves the symmetries and produces f²=A M P(f). Locally d ln f/d ln A=1/(2−d) for d=d ln P/d ln r at f, with other couplings fixed. Thus even a responsive proton mass need not select the coefficient. The solution for an unknown UV coupling was never inferred from the measured proton mass.

### An upper bound independent of the square strength

Define K=8g²P², U=μ², a=2P/f, b=dP/f where d is the dimensionless logarithmic derivative. In displacements x=δr and y=δs the Hessian quadratic form is

    K(y−a x)² + U(y−b x)².

The same form holds for any twice differentiable positive potential minimized along s=r²/M plus the stated stabilizer, with K its normal stiffness in the s coordinate. The first term has a null tangent because its gradient vanishes everywhere on that curve. A Rayleigh test along (1,a) gives

    m_light² ≤ U (a−b)²/(1+a²).

For exact eigenvalues l≤h, their product is KU(a−b)² and h≥K+U. The determinant over the trace gives a lower bound on l. The target squared mass in the frozen model is Ka². Consequently

    l/(Ka²) ≤ [U/(K+U)] (1−d/2)².

For 0≤d≤2/9, reaching 90% of the nominal 9.059 TeV mass needs μ≥√(81K/19)=1.507×10¹³ GeV. At d>.2 even that limit fails at fixed g. For .1≤μ≤2 GeV the pole is between .110 and 2.483 **eV**. The heavy mode is at least 7.297×10¹² GeV. These are local small-oscillation tests, independent of a choice of reheating profile.

The normalized light direction is proportional to (1,z), with z=(Ka+Ub)/(K+U−l). Since l≤U(a−b)²≤U(1−b/a), one has aK/(K+U)≤z≤a. Thus the light eigenstate is almost entirely radial. If m_N=s for both nucleons, the extra unscreened strength relative to Newtonian gravity between nonrelativistic nucleons is

    α = 2(M z/P)²/(1+z²) ≈ 2.08×10¹⁹.

The range box is .0794–1.789 μm. The [Au and Si differential force experiment, Fig. 4](https://arxiv.org/pdf/1410.7267#page=5) places the allowed strength well below 10¹² over this band, using a deliberately loose visual ceiling. For orientation the [earlier Au and Ge experiment](https://arxiv.org/abs/hep-ph/0502025) already tested around 10¹² at 200 nm. Even this loose scale is over seven orders below the candidate. This empirical comparison assumes linear response, no screening, and ordinary mass tracking in both materials. It applies to the added mobile field model only. The baseline 52 μm angle prediction has a different source.

The origin poses a separate problem. On minimizing over s, V(0) cannot exceed its trial value at s=0, μ²P(0)²/2. For P(0)≤P this is ≤3.005×10⁻²⁵ of G⁴ throughout the hadronic box. Holding s off equilibrium would require an extra preparation. Simply increasing g cannot lift this bound. Moreover the formal canonical s quartic in the 1/4! convention is 24g²≈1.81×10²⁶. Its isolated real-scalar one-loop relative running estimate 3(24g²)/(16π²) is far outside perturbative control. This is a warning about the elementary interpretation, not a calculable loop correction in that regime.

## What if P is rigid but runs with the threshold?

At fixed UV coupling with three light flavors, one heavy fundamental changes the one-loop coefficient by 2/3 against b₀=9. Continuity of b₀ ln(Q/Λ) gives Λ_low proportional to Q^(2/27). This is the chiral scaling approximation to the [heavy quark response](https://arxiv.org/pdf/hep-ph/0111229#page=4). Quark mass fractions, multiple thresholds and higher-loop matching change it. Use the [earlier interpolation](../../LAW-0260/chiral/README.md) as a test of sensitivity, with Λₜ=.1, ℓ=2.00713×10⁻¹², Q=60000 and f₀=√(MP) serving only as a reference,

    Q(r)=ℓr+(Q−ℓf₀)(r/f₀)³
    P(r)=P [(1+Q(r)²/Λₜ²)/(1+Q²/Λₜ²)]^(1/27).

This gives d=.222222215. Substituting P(r) directly into the first square gives a radial mass of 8053 GeV, plateau ratio .01941 and slow-roll curvature M²V″(0)/V(0)=8M²ℓ²/(27Λₜ²)≈7.08×10¹⁴, positive. Only the local large-Q power is motivated by perturbative decoupling. The continuation to zero is a trial function. This counterexample shows how sensitive the inflationary potential is to inserting the proton response.

A simpler test with frozen P is V=−P²r²/2+r⁶/(6M²)+P²f²/3. The nonzero minimum has f²=MP but mass 2P, nominal plateau ratio 1.144×10⁻⁷ and absolute slow-roll curvature 3M/P. Freezing P and choosing a special operator ratio can reproduce the scale without reproducing the rest of the card.

## Can a fixed four-form do both jobs?

For a four-form electric variable H with Lagrangian density H²/2−H c r⁴/M² the three-form equation fixes H−c r⁴/M²=−q constant. The energy on that branch is H²/2, as follows by Legendre transformation. This is a [four-form construction](https://arxiv.org/abs/0811.1989) with a different field coupling. Setting c=√2 g, q=√2 G² reproduces the frozen potential. It gives f²=M√(q/c), leaving q/c=P² to explain.

Now try identifying this with the single QCD topological channel, adding √χ θ to H near the aligned point. In canonical radial and angular displacements x and y=fδθ the quadratic potential is (u x+v y)²/2, u=4cf³/M² and v=√χ/f. A CP assignment or CP breaking for the mixed operator would be needed. Even allowing it, the Hessian has rank one. Minimizing over the phase leaves a flat direction. An r-dependent susceptibility inside the square does not fix this at a joint zero. With vanishing independent tilt and vacuum offset the null vector is proportional to (−v/u,1), nearly a pure angle. For the parent trace charge 1/√6 and radial charge dM/f, the projected strength is

    α_null=2(1/√6−d Mv/(fu))²/[1+(v/u)²].

At the nominal mass this gives .33333309. A massless unscreened scalar then predicts γ_PPN=(1−α)/(1+α)≈.50000027. [Cassini](https://www.nature.com/articles/nature01997) found γ−1=(2.1±2.3)×10⁻⁵. The exact shared-source trial fails. Extra potentials may lift it.

### How much partial sharing survives?

Add independent positive radial curvature so the full radial diagonal entry is A≥u². Keep the angular entry v² and mixed entry uv. Define ρ=u²/A. The heavy eigenvalue is at least A and the determinant is v²(A−u²). Hence

    m_light² ≤ v²(1−ρ),    ρ ≤ 1−(λ₀/λ_limit)²

when requiring the force range to be no larger than λ_limit, where λ₀=ℏc/v. This is a necessary condition under the **fixed strength 1/3** test. It also applies to a general two-field Hessian with ρ equal to the squared normalized off-diagonal element. The interpretation as the radial fraction requires the specific single common channel. For a heavy diagonal near 9 TeV the angle admixture in the heavy mode is tiny. This does not justify the same limit for arbitrary extra couplings, screening or light radial masses.

Using log interpolation of [Lee Table 11.4](https://hdl.handle.net/1773/45542) as in [LAW-0260](../../LAW-0260/spin/squeeze.md), the absolute contour crosses at 54.0339 μm and the positive contour at 56.9763 μm. At f₀ with one susceptibility the nominal 52.3247 μm pole leaves the following caps.

| χ^(1/4) in MeV | Absolute convention | Positive convention |
|---|---:|---:|
|75|.03701|.13390|
|75.5|.06226|.15662|
|76|.08670|.17859|

The two conventions use the same data. The 10% test fails on the entire absolute-contour interval and survives on the positive one. A fixed charge projection changes at the sub-ppm level in this minimal perturbation. The bound does not establish the scale relation.

Two opposite radial couplings with equal angular coefficients and opposite fluxes give [(X+Y−q)²+(−X+Y+q)²]/2=(X−q)²+Y². With X=c r⁴/M² and Y=√χ θ they recover both curvatures and eliminate the cross term. More generally the determinant for two gradient rows is their squared oriented area. This escape requires an independent source and relative flux. If one guesses a quantum 2π√χ, the single and paired target values of q correspond to about 9.56×10¹³ and 6.76×10¹³ units respectively. These are ratios only. The quadratic approximation to QCD near θ=0 cannot justify such high branches or the inflationary plateau.

## Scope and reproduction

Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. The 21 Lean checks verify algebraic implications given the specified Hessian, eigenvalue identities and Rayleigh premise. Z3 checks 11 exclusions and 4 satisfiable cases. Arb at 144 and 240 bits bounds the stated inputs and numerical comparisons. Monotonicity over the susceptibility box follows from λ₀ proportional to χ^(−1/2). The trace and determinant bounds avoid subtractive loss in the light eigenvalue. No continuum dynamics, lattice susceptibility, global UV completion or experimental likelihood is certified. This independent review shares LAW-0261's calibrations and Agent B's question. Durations require a mass-frequency conversion, lengths a Compton ruler or calibrated apparatus gap. Ratios survive independent unit changes. A fundamental metric with identical records remains allowed.
