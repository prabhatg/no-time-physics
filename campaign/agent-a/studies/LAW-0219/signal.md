# What a finite frequency experiment costs

[Frequency forecast](response-plan.md) · [Short-window challenge](short-plan.md) · [Timelike cut](cut-plan.md) · [Lean](Signal.lean) · [Checks](verify.py) · [Output](verify.log)

**Hypotheses on every gravity statement.** Keep the [91-group positive stress model](../LAW-0218/response.md) in supplied tower units with squared masses 0≤t≤1, μ=dS/B, B=8 ln(2)/3, M_P²=B/(2π), Mⱼ=∫tʲdμ. Assume flat 3+1 geometry, c=ℏ=1, and the same scalar and transverse traceless linear inverse M₁−J(Q) with J=∫t²/(Q+t)dμ at time-axis Laplace frequency k=√Q. No event rate, nonlinear gravity or absolute scale follows from this assignment. The [order](order.md) is mixing at every design depth n. Here n counts resolution octaves, unrelated to the spectral index.

## Mean response in one mixing model

**A/P/C.** Transmit M₂≈.06504656 times the calibrated low-low single step. On the selected two-step channel transmit the entire signed [parent interior series](../LAW-0218/response.md) −G(A) times the calibrated pair, for all positive depths and ℓ<A≤1/2. The first weight and source data are retained to apply the desired net multiplier. The high-band cutoff ℓ=2^(−n−1) is part of the preparation. Compare the resulting J_order with the supplied inverse through

    R(Q) = Q(M₂−QJ(Q)) = ∫ t³ Q/(Q+t) dμ,     M₃≈.04555699.

We seek |R_order−R|/M₃≤.01. For all A≥0 the bound |G(A)|≤M₃ follows from the characteristic function of a uniform point in the unit disk. The first coordinate has moment (2j)!/[4ʲ j! (j+1)!] at even order 2j by angular and radial integration, odd moments zero. Expand its cosine at frequency √(tA) and average with t³dμ. This reproduces the series by uniform convergence for fixed A.

Under Q² exp(−k(u+v)) times the two-step continuum law, ku and kv are independent with density x exp(−x) on the positive axis, and A is uniform on [0,4uv] conditionally. The chance of A≤ℓ is at most Qℓ/4. For A>1/2 we need k(u+v)>√(Q/2). The sum has density x³ exp(−x)/6 by convolution. [Signal.finite and infinite](Signal.lean) prove its integrated tail T(x)=exp(−x)(1+x+x²/2+x³/6). Therefore

    |R_order−R|/M₃ ≤ Qℓ/4 + T(√(Q/2)),
    |R_order|/M₃ ≤ T(√(Qℓ)).

Replacing G by the single constant M₃ adds at most 1/Q to the first bound because 0≤1−R/M₃≤1/Q. These estimates are about an ensemble mean accessible by expanding-box averaging in the same law. They do not promise a rate on one finite sample.

| Octaves | Q | Error bound, G | Error bound, constant | Decision |
|---:|---:|---:|---:|---|
| 1 | 400 | Retained ≤.01034 of M₃ | Same | Fails |
| 16 | 400 | .001187 | .003687 | Both pass |
| 16 | 10,000 | .01908 | .01918 | Bounds inconclusive |
| 64 | 400 | .000424 | .002924 | Both pass |
| 64 | 10,000 | 6.78×10⁻¹⁷ | .000101 | Both pass |
| 64 | 1,000,000 | 6.78×10⁻¹⁵ | .00000101 | Both pass |

The bounds even certify the entire interval [400,10⁶] at n=64 by taking worst endpoints separately. Every finite design fails at Q=400/ℓ, with retained fraction below .000004. Its strict high-frequency M₃ is zero. Fitting a finite-frequency coefficient does not demonstrate resolved composition. The constant rival needs only the first two moments. An infinite fixed profile can reach smaller A with ever greater noise.

## A stronger resource test at short depths

**A/P.** To isolate the second term from the first, resolve both depths in [1/k,2/k] and require A≥1/(4Q). This is a separate joint path measurement. Normalize by Q². In scaled variables x=ku, y=kv, z=QA the massless target density is dx dy dz/4 up to z=4xy. The total is 35/16 by [Signal.mass](Signal.lean), or .10535726 with the Laplace weight exp(−x−y). Multiply amplitudes by −M₃ for the second inverse term. This test requires access to both legs even though the endpoint estimate above does not.

Let N(Q) count all admissible paths. In the [same profile class](order.md), for outer heights a,c and transverse multipliers m,l the transverse bands have scales a/(km), c/(kl). Their product must be ≥1/8 by integer pairing, so ac≥Q/8. The smaller band has mean 3π C₀ times its squared scale. The larger band contains at most 128 times its squared scale by packing the entire sphere. Distinct primitive directions have chord separation ≥1/(√2 times the larger scale). The resulting bound is

    E N(Q) ≤ 4B (W/Z) Q⁻² ∫_{ac≥Q/8} a²c² w(a)w(c) da dc.

For dyadically spaced Q, the sum of Q up to 8ac is ≤16ac. Thus Σ Q³ E N(Q) ≤ 64 C, C=B Z^(3/2). This uses exactly [Budget.dyadic](Budget.lean) after rescaling the threshold. With m positive target magnitude in normalized units and V_Q the corresponding absolute transfer, [Signal.cost](Signal.lean) gives

    E[V_Q²] ≥ m²/E N(Q).
    max over L octaves of E[V_Q²]/Q³ ≥ L m²/(64C).

For one fixed profile this ratio must diverge along the octaves. The sharp growth for a design covering L settings is linear in L after dividing by Q³. Indeed in the flat design 32≤Q≤1/(4ℓ) ensures all tested chords are covered. The [exact angular integrations](verify.log) give

    E N_selected = π² K κ (392/9−1/32)/Q³,
    E Σ (Q² weight)² = Q³ (8 ln 2−2)/(16π² K κ).

For the total second moment, at a high root use the same d² multiplicity bound. At a low root all relevant high heights satisfy Q/16≤c≤8Q, so at most nine dyadic shells contribute, including boundaries. Their conditional normalized mean is O(Q²) by the long-window packing bound, while the unconditional mean is constant. The grouped diagonal is O(n Q³), hence so is the total. The bounds persist with the Laplace factor between exp(−4) and exp(−2). The covered range has n−O(1) dyadic Q levels. In contrast a single normalized low-low leg requires only order Q noise power, since its mean count scales as Q⁻¹ and degree is bounded.

**C.** Even seeing one selected turn with probability .95 requires at least .95/E N_selected launches by the union bound, also valid without independence for identical event-rooted marginals.

| n=64 | Mean selected turns per launch | Necessary launches, rounded down |
|---:|---:|---:|
| Q=400 | 4.5981×10⁻⁸ | 20,660,919 |
| Q=10,000 | 2.9428×10⁻¹² | 322,826,873,460 |
| Q=1,000,000 | 2.9428×10⁻¹⁸ | 3.228×10¹⁷ |

These are necessary exposure budgets for this selected short-window instrument. They are neither sufficient for precision nor universal event counts for other experiments.

## Particle and probe controls

**C/A.** The [three-pole scalar rival](../LAW-0218/spectrum/README.md) preserves the photon and M₀ through M₅ within the exact quadrature construction, with relative J deficit below 1.58 parts per billion for Q≥2. All its other nodes avoid the squared-mass interval [.08,.10]. [Arb](verify.py) bounds the original photon-subtracted μ mass there above .145 and the t²dμ weight above .00093 by endpoint monotonicity of the threshold factors. The rival gives zero. This is a timelike spectral discriminator if those weights are accessible. No conversion to an accelerator cross section or new particle is claimed.

The [magnetic aperture](probe/README.md) tests a different chord band around A=1. The same order can supply it without changing its intensity. Add a separate output accepting all three heights in [1,2] and endpoint pairing −1. For A∈[.9801,1.0201], a∈[1.2,1.5] suffices to put c=2/(Aa) strictly in [1,2]. Hence the corrected hard-band D₂, with Z=19/4 for the entire process, is bounded below there. Reweight by its reciprocal times −G(A)/(4π²). With bounded depths the degree and weights are bounded. This gives the compressed response on that aperture, still using chart labels. The resolved continuum is a rival. Both prescribed Wilson extensions fail [minimal coupling](probe/state.md) when extended to the full light cone.
