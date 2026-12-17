# A hidden improvement of the actual projected pair determinant

[Forecast](plan.md) · [Trace-free extension](extension.md) · [Arb calculation](spectrum.py) · [Intervals](spectrum.csv) · [Lean](Hidden.lean)

**Certified counterexample under a supplied covariant completion.** Knowing even both flat bound states, their stress Ward identities and their mass shifts under external curvature does not determine Newton's coefficient. This argument studies two charged Dirac flavors and one relative ring determinant. It is separate from the [many-species test](README.md). No microscopic rule selects the covariant completion, the radial truncation, or the improvement used to attack uniqueness.

## Counting the pair once

Use the unchanged [orbital projection](model.py) from [LAW-0202](../../LAW-0202/fermion/interaction.md). This is shared implementation, so the audit does not independently verify the Born vertex. Use 10 radial nodes, 26 directions, relative cutoff 2 and zero pitch, q=e²=1/8, P=0. With H the 80-dimensional sum of free energy, Coulomb and transverse terms, source f and u=√H f, define

    X₀=H²,      U=uᵀu,      X=X₀−2uuᵀ/c,      g=2U/c.

For each alternative mass m=1.50 or 1.99, v=(X₀−m²)⁻¹u, c=2uᵀv. Both forward and backward terms enter through H². Since X₀−m² is positive definite, X−m² is congruent to the orthogonal complement projector of (X₀−m²)⁻¹ᐟ²u. Thus v gives the unique lowest state, with eigenvalue m² in X.

Take the continuum Dirac pole of each charged flavor, mass one. Promote the full internal space to complex scalars with operator −∇²+X and **divide by** the determinant of −∇²+X₀. At a fixed flat squared four-momentum z the ratio is 1−(2/c)uᵀ(X₀+z)⁻¹u by the rank-one determinant formula. This recovers the entire projected auxiliary inverse normalized to no contact. It avoids treating the bound state as an extra elementary particle with its own ultraviolet level count. The reference subtraction defines a ring contribution. It does not count 80 physical ghost fields or prove a unitary all-orders theory. This completion imposes relativistic motion of the rest levels. It omits any dynamical derivation of the moving stress, electromagnetic contact variations and the full fermion cuts.

Use the common proper-time cutoff on the two matrix determinants before subtraction. This choice matters at finite cutoff and need not agree with applying a cutoff to a single nonlocal auxiliary operator. With Jₙ as in the main report, the extensive vacuum in units of 1/(16π²) and the additive shift of C=6π/G are

    4 J₃(1) − Tr[J₃(X)−J₃(X₀)],     ΔC=Tr[J₂(X)−J₂(X₀)].

The charged term in C is 2 J₂(1). Tr(X₀−X)=g implies ΔC=g log L²+O(1) as cutoff L→∞ at fixed internal dimension. The additional elementary pole instead contributes L²+O(log L). The common volume term preserves the lapse and homogeneous scale ratio 1:3 and remains nonzero.

## Curvature hidden from the calibrated probes

Gram–Schmidt on both v vectors gives a,b. Put P=I−aaᵀ−bbᵀ. Take w=Pu/‖Pu‖ and let z₋ and z₊ be normalized projections by P of the innermost and outermost radial parts of u. These vectors are well defined by positive interval norms. The retained fraction ‖Pu‖²/U is in [.208732,.208733]. Define

    J=wwᵀ,       or       J=z₊z₊ᵀ−z₋z₋ᵀ.
    X → X+ξ g R J.

All quantities use the charged mass as unit, so g in the vertex is g divided by that mass squared. Leave X₀ unchanged. The second J is traceless. The improved vertex switches off with the contact and was allowed both rest calibrations, more information than a model with one fixed mass. Both alternatives preserve each calibrated state because Jv=0. In a smooth weak geometry the bound scalar equation remains unchanged, even at nonconstant R. This is an exact null in that internal channel. The rest of the spectrum can respond. The construction preserves all flat action values and homogeneous volume terms. It need not preserve unmeasured off-shell stress.

For transfer q and p′=p+q, the minimal scalar stress vertex is

    Tμν=p′μpν+p′νpμ−δμν(p′·p+X).
    qμTμν = pν(p′²+X)−p′ν(p²+X).

The improvement adds a multiple of (q²δμν−qμqν)J and its contraction vanishes. Lean checks one arbitrary component after clearing units and the block annihilation lemma. In the heat trace at linear order in curvature, cyclicity gives the correction −6ξg Tr[J J₂(X)] to C even when J and X do not commute. The signed shift measures a response of the uncalibrated channel. An additional off-shell probe of Tr[J(X(R)−X)] at known nonzero curvature and fixed kinetic geometry gives ξgR Tr J². Since J≠0 this identifies ξ in the single-parameter family. It requires preparing or reconstructing the unbound channels and an independently calibrated metric. No low-cost detector for this extra observation is assumed.

## Certified comparisons

At L=128 the charged contribution is 32747.75. The table uses ξ=1 and reports total C for the last three columns.

| Bound mass | True ring ΔC | Elementary pole alone | Minimal C | Rank-one C | Traceless C |
|---|---:|---:|---:|---:|---:|
|1.50|69.3978|16363.04|32817.14|−925705.38|36863.55|
|1.99|45.8973|16349.35|32793.64|−621921.39|35670.21|

The hidden rank-one vertex reverses the sign in 10/10 cases. The [exploratory traceless challenge](extension.md) preserves both the positive sign and the leading quadratic divergence, yet changes C by 12.33% and 8.77% at L=128. All ten changes exceed 1%. This relative effect ultimately vanishes in the two-flavor example as log(L)/L². Neither improvement predicts G. The hidden dimension is an independent assumption of these rivals.

## Certification details

Arb encloses the common H. Ten symmetrized Newton steps starting at I give a trial Y. Both Y and H exceed I by strict diagonal dominance after subtraction. The residual ‖Y²−H‖F<2×10⁻²⁵ implies ‖Y−√H‖F<10⁻²⁵ by the inverse Sylvester bound for positive operators. X₀−m² is tested by transformed strict diagonal dominance, also proving the trial congruence invertible.

Floating proposals V,D for each symmetric mass matrix M must satisfy ‖VᵀV−I‖F<10⁻¹² and ‖M−VDVᵀ‖F<8×10⁻¹⁰. D has entries between 1.1 and 25. The orthogonal polar factor O is within 10⁻¹² in operator norm by the scalar singular-value bound. Hence ‖M−ODOᵀ‖<10⁻⁹. All interpolated spectra stay above one. Duhamel's formula bounds the exponential difference by τ exp(−τ) times this error. Integrating gives the J₂ and J₃ errors used in the code, multiplied by 80 for traces. For projected J₂ also add 3×10⁻¹²/h for replacing O by V. This requires no eigenvalue-spacing assumption. CSV intervals are paired lower and upper ticks of 10⁻⁶. Positive and negative rivals use ±1 for ξ, critical ξ marks zero C, and relative is the fractional change from the traceless vertex.

A preliminary generic minimum of two for the unsquared H was too strong. The first binary square-root proposal also gave unnecessarily broad matrix intervals. Two Newton updates from a floating matrix did not commute accurately enough. The certified version uses iteration from identity and tests the spectral floor on the squared matrices. An initial Lean arithmetic tactic did not distribute twice a product, and the final check rewrites twice an integer as a sum.
