# Can an unusual early history rescue the past cone?

**Independent mathematical review.** The unit coefficient fails even if the early expansion rate is singular relative to ordinary radiation. At smaller coefficients there is exactly one regular radiation solution for fixed positive ordinary densities, and it never accelerates. Removing all ordinary matter allows an accelerating control. These results are analytic. [Lean](ConeReview.lean) and [Z3 and Arb](check.py) check specified algebra and constants. [Design](design.md) · [Lean axioms](ConeReview.log) · [Intervals and solver results](check.log).

## A monotone operator

Take an expanding spatially flat FLRW universe with the full causal past from a=0, no other constant, separately conserved dust and radiation, and positive β. The mean density prescription is β M²/√V. Write F=H², B=Bᵣa⁻⁴+Bₘa⁻³, with the densities divided by 3M². In c=1 units the proper-time measure is da/(a√F). Then

    F=B+T[F],      T[F]=β/(3√V[F]),
    V[F](a)=(4π/3)∫₀ᵃ b² db/√F(b) [∫_{b}^{a} dc/(c²√F(c))]³.

The inner integral runs from b to a. T is order preserving and homogeneous of degree one. It commutes with replacing F(a) by F(ta) for constant t>0, by cancellation of the three spatial powers under variable substitution. For F=L a^(−2k), k>0, the exact response is

    P(k)=(k+3)(2k+2)(3k+1)4k,
    V=8π/(P(k) F²),       T=γₖ F,       γₖ=β√(P(k)/(8π))/3.

For example, introduce Jⱼ=∫a(η′)⁴(η−η′)ʲ dη′ with conformal time η from the bang, V=4πJ₃/3. Then dJ₀/d ln a=a³/H and dJⱼ/d ln a=jJⱼ₋₁/(aH). The power-law integrals have exponents (j+1)k+3−j, yielding the four factors in P. The derivation also works at k=1.

## The early constraint needs no regularity ansatz

If B contains a term D a^(−2k), D>0, then F≥D a^(−2k) throughout the past. Reinsert this lower bound into T. After i steps F≥Lᵢ a^(−2k) with L₀=D and Lᵢ₊₁=D+γₖLᵢ. When γₖ≥1 the bound grows at least linearly in i at every fixed a. No finite F can satisfy it. The radiation threshold is βᵣ≈.3669328074. Even with only dust the threshold is βₘ≈.5519413806. Both exclude β=1. Any finite initial slice or modification to the early count invalidates this iteration unless the power-law inequality can be reestablished.

## Existence, uniqueness and a bound on every epoch

Let Bᵣ,Bₘ>0 and β<βᵣ. Start F₀=B and iterate Fᵢ₊₁=B+T[Fᵢ]. These functions increase with i. For each 0<t<1 the inequalities

    t⁻³ Fᵢ(a) ≤ Fᵢ(ta) ≤ t⁻⁴ Fᵢ(a)

hold first for B and then by order preservation, homogeneity and dilation symmetry at every iteration. Comparing the entire past with dust and radiation powers anchored at the current Fᵢ(a) gives γ(1.5) Fᵢ≤T[Fᵢ]≤γ₂ Fᵢ. Thus Fᵢ≤B/(1−γ₂). The limit satisfies the equation by dominated convergence in V, using Fᵢ≥B and finite V[B]. The dilation inequalities pass to the limit, implying continuity and, by differentiation of the integral equation for positive a,

    3/2 ≤ n=−d ln H/d ln a ≤ 2,    q=n−1≥1/2.

Here the integrable radiation bound controls the early endpoint including the first volume derivative. The iteration gives the least positive solution. For any two solutions bounded relative to B on (0,A], take r=sup F₁/F₂ over the interval. If r>1 then F₁/F₂≤r−(r−1)B/F₂, uniformly strictly below r, a contradiction. Reverse the roles for equality. A nonvanishing ordinary radiation fraction at early times suffices. This proof leaves open solutions unbounded relative to radiation at subcritical β.

The ratios a⁴F near the bang and a³F near infinity have finite positive limits by monotonicity and the bounds from B. Hence F(ta)/F(a) tends to t⁻⁴ and t⁻³ respectively. Applying dominated convergence after scaling the integration interval to [0,1] gives X=T/F→γ₂ and γ(1.5). The dominating kernel comes from the lower dust bound in the dilation inequalities. Thus **X_late/X_early≈.664804** independently of β. The same slope bounds apply to T[F], hence the conserved component has 0≤w≤1/3. This is a background pressure result, without a perturbative sound-speed model.

## Rival and scope

For B=0 the ratio argument has no strict gap. A self-similar solution requires γₖ=1. At β=1 the exact positive root gives a∝t^1.051084878 in proper time. It accelerates. It has no era with measured radiation or dust under this same law. Metric proper time, spatial flatness, the matter densities and conversion between count and volume are supplied. A count clock or ruler was not derived.

Lean checks growth of the iterated lower bound, invariance algebra for moment faces, a derivative identity, a local contraction weight and tracking at a fixed point. In the auxiliary moment notation uⱼ=d ln Jⱼ/d ln a, b=−(d ln B/d ln a)/2, n=(1−X)b+Xu₃/4, and X′=2X(n−u₃/4). The derivative identity gives X′(u₃/4−b)=−2X(1−X)(b−u₃/4)². Z3 checks the ratio gap, iteration ceiling, upper face, derivative sign and two fixed-point controls. These algebraic checks do not formalize the integral argument. Run bash replay.sh with the parent environment.

## Stronger result after the initial review

Agent A proposed using the infimum of n to remove the regular radiation assumption. My independent check replaces a compactness step by the integral estimate below. This proof also covers subtraction of the coherent constant. The earlier uniqueness result retains its regularity restriction.

Take either F=B+T or F=B+g(T) with g(T)=√(c²+T²)−c and **constant** c≥0 in H² units. Thus the case c=0 is included. The matter term B contains dust or radiation or both. For finite positive F,V on 0<a≤A, enforce the same full-past Friedmann equation at every earlier a, with no lower time cutoff. A is any finite upper endpoint in the expanding solution. Here g≤T and g≥T−c. For a positive matter coefficient D, take A₀ small enough that B−c≥(D/2)a^(−2k) throughout 0<a≤A₀. The iteration above with D/2 then forces γₖ<1. In particular γ(1.5)<1 even in the dust-only case. This threshold uses no early asymptotic expansion.

Let X=g(T)/F, Y=T/F and e=d ln g/d ln T=1+c/√(c²+T²)∈[1,2]. Then, with prime denoting d/d ln a,

    X ≤ Y ≤ 1+c/B(A),      Y=β√(u₀u₁u₂u₃/(8π))/3,
    n=(1−X)b+Xe u₃/4,     b=−(ln B)′/2 ∈ [3/2,2],
    u₀′=u₀(3+n−u₀),       uⱼ′=uⱼ(n−1+uⱼ₋₁−uⱼ)  for j≥1.

These equations follow by differentiating the moment integrals. F≥B implies a finite past conformal span and convergence of the integrals and their first derivatives at every positive a. The product identity follows from multiplying u₀=a³/(HJ₀) and uⱼ=jJⱼ₋₁/(aHJⱼ).

First all uⱼ and n are uniformly bounded above on this interval. For a positive integral J(N)=∫_{−∞}^N f(s) ds, N=ln a, if (ln f)′≥d>0 then J≤f(N)/d, hence J′/J≥d. An upper slope bound D>0 similarly gives J′/J≤D. Apply this successively to J₀ through J₃ using their derivatives above. From n≥0 we get u₀≥3, u₁≥2, u₂≥1 and u₃>0. The upper bound on Y gives a finite upper bound on u₃ since β>0. This bounds n, then all the uⱼ by the upper slope argument. The ODE now also bounds all uⱼ′.

Write m=inf n on this interval. Reapplying the lower slope argument yields uⱼ≥vⱼ(m)=(j+1)m+3−j, using positivity for the last bound if m=0. Suppose m<3/2 and take a sequence Nᵢ with n(Nᵢ)→m. Since

    n−m=(1−X)(b−m)+X(eu₃/4−m)

is a sum of nonnegative terms, along this sequence X→1 and u₃→4m. If m=0 the bounded product formula gives Y→0, contradicting Y≥X. Thus m>0.

Set hⱼ=uⱼ−vⱼ(m)≥0 and h₋₁=0. Then

    (ln uⱼ)′=(n−m)+hⱼ₋₁−hⱼ,      hⱼ′≥−U hⱼ

for a common finite upper bound U on the uⱼ. As h₃(Nᵢ)→0, the differential inequality gives h₃(s)≤exp(U)h₃(Nᵢ) uniformly on [Nᵢ−1,Nᵢ]. Integrating the logarithmic identity for j=3 on that interval forces ∫h₂→0 because the endpoint log difference goes to zero and n−m≥0. Uniformly bounded derivatives and nonnegativity then imply h₂→0 uniformly there. Iterating gives h₁,h₀→0 there too. All four entries thus tend to v(m) on the chosen sequence. This forces Y→γ(m)<γ(1.5)<1, a contradiction.

Consequently **n≥3/2 and q≥1/2 on every such solution**, including any with F/B unbounded towards the bang. This conclusion is independent of existence or uniqueness of an irregular solution. Keeping the coherent constant inside the RMS without subtraction changes e to a number below one. A finite initial surface changes the integral slope bounds. Neither modification is covered by this theorem.
