# How expensive is a causal-past indicator?

**Independent mathematical review.** A finite multiplet of stable free scalar fields can imitate the calibrated response to arbitrary accuracy on a specified band. The minimum total absolute residue grows as **Θ(log²(1/ε))** there, allowing the number of fields to increase. A fixed finite coupling budget rules out an exact indicator. At 1% the five-field construction costs 32, versus at least 198 in the high-frequency-normalized two-field class. Its interior response at proper separation 8 still misses by 35.54%.

[Protocol](plan.md) · [Exact and interval tests](check.py) · [Output](check.log) · [Lean](Spectral.lean) · [Axioms](Spectral.log)

## Observable and assumptions

Use flat 3+1 spacetime, canonical positive kinetic matrix, real symmetric nonnegative squared mass matrix, local linear input u and independent readout v with no derivative or contact terms. Work in a mass eigenbasis. A positive definite constant kinetic matrix can first be whitened. Prepare the retarded state with no incoming field. The experimenter supplies a unit impulse and a calibrated momentum and clock reference, then extracts a spatial Fourier component and a one-sided Laplace transform. Let z=(s²+|k|²)/μ² with s>0. Express tⱼ=mⱼ²/μ² and lengths in units 1/μ. Absorb dimensional factors into the calibrated couplings. The dimensionless response is

    R(z) = Σ cⱼ/(z+tⱼ),   cⱼ=uⱼvⱼ,   tⱼ≥0.

For the operator ∂time²−∇², the retarded fundamental solution is the spherical impulse δ(time−r)/(4πr), as follows by integrating the radial wave equation. Acting with the wave operator on Θ(time−r)/(8π) gives exactly that impulse. Thus the normalized interior-of-cone target has response 1/z². This is a deterministic kernel test. The subsequent division by the past volume, stress response to a field and noise covariance require additional dynamics.

Demand Σc=0 to remove the prompt wavefront. A self-channel with v=u then vanishes identically. A cross-channel can have signed residues while its field Hamiltonian is positive. The cost C=Σ|c| satisfies C≤‖u‖‖v‖ by Cauchy, with equality for uⱼ=√|cⱼ| and vⱼ=sign(cⱼ)uⱼ. Combine coincident masses before quoting the cheapest realization. This product does not fix the energy cost on its own. The source strength and detector gain could trade against each other. Finite impulse preparation and detector noise are omitted. Field count and mass tuning are separate resources.

## Lower bound from finite samples

Assume |1−z²R(z)|≤ε on [1,2]. Choose n≥2 equally spaced nodes zᵢ from 1 through 2 including both endpoints. With Tₙ(cos θ)=cos(nθ), form the rational witness

    h(t)=P(t)/Q(t)=d+Σ aᵢ/(t+zᵢ),
    P(t)=(1+t/2)ⁿ Tₙ((1−t/2)/(1+t/2)),
    Q(t)=∏(1+t/zᵢ).

On t≥0 each denominator factor dominates 1+t/2, so |h|≤1. The constant d cancels from Σcⱼh(tⱼ). Comparing the remaining samples with the target and differentiating h at zero yields

    C ≥ Σ aᵢ R(zᵢ) ≥ D − ε B,
    D = Σ aᵢ/zᵢ² = −h′(0) = n²−n/2+Σ1/zᵢ ≥ n²,
    B = Σ |aᵢ|/zᵢ².

The first inequality and sample-error bound are proved in Lean under the supplied witness assumptions. For a continuum use the same proof by integration against a finite signed spectral measure. The polynomial follows by taking the real part of (1+i√(t/2))^(2n). Hence |P(−zᵢ)|≤4ⁿ. The residue is zᵢP(−zᵢ)∏_{j≠i} zⱼ/(zⱼ−zᵢ). With grid spacing 1/(n−1) this gives

    B ≤ 4ⁿ [4(n−1)]^(n−1)/(n−1)! ≤ 48ⁿ

by the elementary factorial lower bound from integrating log x. Take n=floor(log(1/ε)/log 48) for sufficiently small ε. Then C≥n²−1. For the table we use exact fractions and the strongest checked witness through n=21, including the single-node control z=1. For each n the evaluator checks the polynomial identity at n+1 points, independently of the residue derivation.

## Constructive upper bound

Choose n+1 poles at tⱼ=(1−cos(jπ/n))/2 for j=0,…,n. Use the negative derivative at zero of the polynomial interpolant through these nodes, applied to f(t)=1/(z+t). The weights are cⱼ=−Lⱼ′(0) for cardinal polynomials Lⱼ. Explicitly c₀=Σ_{j>0}1/tⱼ and cⱼ=2(−1)ʲ/tⱼ for 0<j<n, with cₙ=(−1)ⁿ. To see the endpoint factors, the nodal polynomial in x=1−2t is proportional to (1−x²)Tₙ′(x). Its derivatives at interior extrema are −n²(−1)ʲ by the Chebyshev equation, twice that magnitude at the endpoints. This gives the ratios in the cardinal derivatives.

The rule annihilates constants and gives −1 on t, fixing the wavefront and high-frequency amplitude. The alternating signs make C precisely its value on Tₙ(1−2t), namely 2n². The interpolation remainder is

    f(t)−p(t) = ∏(t−tⱼ) / [(z+t) ∏(−z−tⱼ)].

Differentiate at zero to obtain 1−z²R(z)=∏_{j>0}tⱼ/(z+tⱼ). On the entire half-line z≥1 this is at most 2⁻ⁿ. This proves the matching upper order. The numbers below use the first n certified by the sharper product test at z=1. Pole masses are chosen with arbitrary precision.

| Relative tolerance | Universal C floor, rounded down | Fields | Constructive C | Two-field C floor for z≥1 | Absolute relative timelike miss at τ=8 |
|---|---:|---:|---:|---:|---:|
| 10⁻² | 7.318 | 5 | 32 | 198 | .35542 |
| 10⁻⁴ | 16.320 | 8 | 98 | 19,998 | .000912 |
| 10⁻⁸ | 49.594 | 14 | 338 | 199,999,998 | 3.76×10⁻¹² |
| 10⁻¹⁶ | 168.67 | 25 | 1152 | 19,999,999,999,999,998 | 2.06×10⁻³³ |

The two-field column also requires exact high-frequency normalization. For squared masses x<y the response is 1/[(z+x)(z+y)]. At z=1 the tolerance gives y≤ε/(1−ε), hence C=2/(y−x)≥2(1−ε)/ε. Masses 0 and ε/(1−ε) attain it. If only a single calibration is known, x=0, y=1, coefficients 2 and −2 match at z=1 and overshoot by a third at z=2. Reversing the alignment reverses the sign. Z3 checks these reduced constraints.

For an independent interior test, the retarded massive Green function divided by 1/(8π) away from the wavefront is −t·2J₁(√t τ)/(√t τ). This follows by solving f″+3f′/τ+tf=0 with regular value −t, fixed by cancellation of the mass term on the light front. Arb evaluates the weighted response at τ=1,8. The five-field response misses by only 8.31×10⁻⁸ at τ=1. The late-time failure shows that even uniform accuracy on z≥1 does not guarantee accuracy at a chosen proper separation. For any fixed finite spectrum the interior massive terms ultimately decay by Bessel asymptotics, while the massless term has no interior. The target remains constant.

## Scope and remaining loophole

For finite C, |R(z)|≤C/z also excludes the exact double pole as z→0. Even for an infinite locally finite spectral measure satisfying ∫d|c|/(1+t)<∞, z|R(z)| stays bounded for 0<z≤1 by this weighted integral. Equality on an open positive interval would extend along the positive axis by analyticity. A derivative of a point mass at zero would reproduce the target formally, but is not a spectral measure of ordinary finite-norm vectors. Models with time-dependent backgrounds, nonlinear source, repeated nonreciprocal propagation, additional detector integration or nonlocal couplings lie outside this proof. Distinguish these experimentally by measuring the prompt channel, both diagonal responses, input normalization and late timelike response independently. The order's counts supply neither the Laplace clock nor the spatial Fourier scale here.

All asymptotic arguments are analytic. Three Lean statements check the finite dual inequality, two-pole identity and a quadratic norm inequality. The numerical witnesses use exact fractions, Arb conditional on the chosen real nodes and Z3. No empirical tolerance or detector sensitivity is inferred.
