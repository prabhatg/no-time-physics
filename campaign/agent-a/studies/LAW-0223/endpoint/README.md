# Can energy positivity or extra records fix the wave?

[Initial challenge](plan.md) · [Expansion control](extension.md) · [Lean proofs](Endpoint.lean) · [Axioms](Endpoint.log) · [Checks](check.py) · [Log](check.log)

**Decision.** Positive null energy permits the exact two-history ambiguity in the parent analysis. Even with a strictly expanding FLRW background satisfying the dominant energy condition, a separate adversary can conceal an order-one change of wave normalization from all interior order records at any fixed finite exposure. This is a uniform obstruction over preparations without a common bound on the variation of the metric. It leaves possible convergence on each fixed smooth profile.

A denotes analytical reductions, P a Lean proof and C an interval or algebraic certificate. All matter tensors here are defined by the chosen metric via the Einstein equation, with positive Newton coefficient and no separate cosmological constant. No action producing the profiles is inferred. Units have c=1. No physical observations enter.

## Energy conditions · A

Write b=1/a for the inverse scale factor. In four dimensions the conformal metric b⁻²η has Einstein tensor, in the convention giving positive flat FLRW density,

    2 b⁻¹ ∂ᵢ∂ⱼ b + ηᵢⱼ [3 b⁻²(∂b)² − 2 b⁻¹ □flat b].

For example the connection is −(δᵏᵢ bⱼ+δᵏⱼ bᵢ−ηᵢⱼ bᵏ)/b. Inserting it yields the displayed tensor, with divergence zero in the curved metric. If b depends on a single null coordinate x, only 2b″/b times the null covector square remains. This is null radiation, satisfying both the null and dominant energy conditions for b″≥0. Scalar curvature vanishes even when the tensor is nonzero.

For dependence on conformal time alone in flat FLRW the comoving density and pressure multiplied by 8πG are 3b′² and 2bb″−3b′². The null energy condition is b″≥0. The dominant condition also requires bb″≤3b′². Expansion requires b′<0. Constant normalization or positive affine rescaling of the argument does not change these tests. A finite-thickness FLRW diamond generally has a different count distribution from a diamond with null-coordinate density.

## Exact matched histories · A/C

Use [the parent projection](../pair.py). Put u=√F, D=1+u(1−u)P(u), v=u(1−u)D, J=2uv, g=1+dJ/dF=(1−u)H, H=3+u(3−5u)P+u²(1−u)P′. Here v is du/ds for s=logit x. Normalize W=1. The measured density gives

    b(x)=√[x(1−x)] B(s),     B=(6/(Jg))^(1/4),
    b″(x)=[B_ss−B/4]/[x(1−x)]^(3/2).
    V=v (Jg)′/(Jg)=N/H,
    N=2(1−2u)DH+u(1−u)(DH)′.

Primes in the last two lines denote u derivatives. Since B_s/B=−V/4, the decisive sign is

    16(B_ss−B/4)/B = V²−4vV′−4 = u²(1−u)² Q/H²,
    Q=[N²−4v(N′H−NH′)−4H²]/[u²(1−u)²].

SymPy verifies cancellation at both endpoints, and Arb encloses all Bernstein coefficients of D,H,Q on [0,1]. For power coefficients pⱼ the Bernstein coefficient at i of degree n is Σⱼ≤ᵢ pⱼ binom(i,j)/binom(n,j). Nonnegative Bernstein basis functions sum to one. The [log](check.log) prints lower control values, with enclosing intervals. For the endpoint value of Q use half the second derivative of its numerator.

Let P=C±r(u²+αu+β) with α=−1.0442993532720073 and β=.236020429128338 each allowed ±10⁻¹¹. This covers the parent coefficients. Equality of the parent statistics requires the exact projection, not rounded coefficients. For I(u)=∫₀ᵘ P/D, x=u/[u+κ(1−u)exp(I(u))] with κ>0. Hence A=exp(−I(1)/2)(H(1)/3)^(1/4) independently of κ. Acb integrates at the coefficient midpoints. Varying the coefficients moves I by at most 2×10⁻¹¹ because D≥1 for these positive P (the quadratic has max absolute value below .25 by checking its endpoints and stationary value), and ∂(P/D)/∂P=D⁻².

| C | r | A plus | A minus | A minus / A plus | Energy and expansion test |
|---:|---:|---:|---:|---:|---|
| .7 | .5 | .598008 | .649245 | 1.08568 | Both pass null energy. The plus branch contracts near the end if read as FLRW. |
| .25 | .2 | .836940 | .857743 | 1.02486 | Both pass null energy and can expand throughout. The plus branch then fails FLRW dominant energy. |

Indeed b′/b=(2−4x−V)/[4x(1−x)]. At u=1 put M=lim (2+V)/(1−u)=−(2H+N)′(1)/H(1). Its comparison with 4κexp(I(1)) determines the final sign. When M exceeds the latter the final derivative is negative, hence so are all previous derivatives by convexity. This holds for the second row with κ=1/16. The first row plus branch has M<0 in every gauge. The end value of bb″/b′² is Q(1)/[H(1)²(M−4κexp(I(1)))²] for nonzero limiting derivative. It exceeds three on the second row plus branch whenever that branch is expanding to the end, since Q(1)/H(1)²>3M². The endpoint with zero derivative also fails by continuity of b″>0. As a separate negative control, C=.7 and signed scale −.8 yield Q(1)<−71 and violate null energy near the end.

## Whole-record adversary · A/P/C

Take n≥1 expected interior events and R≥1 independent trials, any finite nR. The observer gets both labeled tips and every intervening order relation. The metric normalization, emitter waveform, calibrated endpoint rulers and external regions are not separately observed. Choose 0<ε≤10⁻⁴/√(nR). Compare b=1 and

    b(y)=1+(1−y/ε)₊⁴.

This positive C³ pulse has b″≥0 and zero derivative outside its cap. On a null-coordinate diamond the reference marginal of y is 6y(1−y). Its cap has probability 3ε²−2ε³≤3ε² (P, cap). The weight h=b⁻⁴ is in (0,1] and W=E h≥1−3ε². Normalize h by W to preserve the entire Poisson number law. The relative direct amplitude A is invariant under this rescaling. It equals 1 for the baseline and 1/(2√W) for the pulse, close to .5. Since the causal order is conformal, coincident coordinates mean identical records.

**P** For arbitrary reference probability, Endpoint.normalization gives E|h/W−1|≤2(1−W). **A** Couple the two Poisson processes by the pointwise minimum intensity, adding independent residual processes in each world. The probability of any discrepancy over R trials is bounded by the mean total residual count nR E|h/W−1|≤6nRε². This bounds total variation, even if the reader uses the entire induced order. The same argument works at fixed integer occupancy by independently coupling each point. This is indistinguishability to stated precision. The two full distributions are not identical.

### Strengthening to finite-width expanding FLRW · A/P/C

Take κ=ε/32, λ=1−κ, b₀(s)=1−λs, y(s)=κs/b₀(s), b₁(s)=b₀(s)b(y(s)). Use a common conformal-time interval s∈[0,1]. Both metrics expand. Here

    b₁′=−λ b + b′(κ+λy),    b₁ b₁″=b b″(κ+λy)².

For z=y/ε∈[0,1], 0≤b₁ b₁″≤12 b[(1−z)(1/32+z)]²<bλ²≤b₁′² by Endpoint.profile and Z3. Outside that cap b₁″=0. Both worlds obey the dominant energy condition throughout the observation window. In the thin limit s=x the baseline weight 6x(1−x)b₀(x)⁻⁴dx equals 6y(1−y)dy/κ² by direct substitution. The endpoint product rescales by 1/κ, so the target A for a null wave across the same **time range** remains 1 or 1/(2√W).

At finite width choose the short to long null extent ratio 0<τ≤κ/8. With both scaled null coordinates x,t in [0,1], the conformal time is s=(x+τt)/(1+τ). The calibration tips are timelike. The target concerns propagation on the light cone in the same history. We never evaluate a null delta as a regular value at the timelike tips.

Now 7/8≤b₀(s)/b₀(x)≤9/8 since |s−x|≤τ and b₀(x)≥κ. The pulse condition y(s)<ε implies y(x)<1.5ε by x≤s(1+τ). The finite baseline cap thus has probability at most (9/7)⁴·3·(1.5ε)²<19ε². Renormalize each finite volume separately by an overall constant to give n expected events at the common physical density. A, expansion and energy signs are unchanged. The same coupling gives total variation at most 38 nR ε²≤4×10⁻⁷ (C). No equality of the finite FLRW moments is asserted.

### Cost of estimating the amplitude

A randomized reader can use the same random seed in the coupling. The two 1% acceptance sets are disjoint (C). On agreements at most one world succeeds. By Endpoint.transfer (P) the sum of success probabilities is at most 1+4×10⁻⁷. At least one success probability is ≤.5000002, failing the proposed .95 target.

A signed response could instead aim for agreement only in expectation. If both absolute mean errors are ≤.01, then their means differ by at least .47. Let X,Y be the coupled responses and δ=38 nR ε². **P** Endpoint.cost proves

    (E X−E Y)² ≤ 2δ(E X²+E Y²)

for integrable readings with finite second moments that agree except on a hit event of probability at most δ. **C** The larger second moment then exceeds 138000. The lower bound .47²/(152 nR ε²) diverges at fixed nR as ε decreases. Uniform finite noise over this class is impossible even with all interior relations. This result concerns a calibrated scalar signal and need not apply to a different target with a fixed smooth detector or to a prior imposing common regularity and endpoint control.

The profiles vary with the allowed exposure. Each construction uses a background null direction or FLRW time, prescribed conformal geometry and independent volume normalization. The calculation derives neither a clock nor a spatial length from these events. A fundamental metric is compatible in both cases. Supplying observations of the emitter or width restrictions can remove this adversary. The agent doing this review had the parent ansatz and sought adverse energy and access controls, independently of the numerical projection.
