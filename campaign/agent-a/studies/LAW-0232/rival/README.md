# A finite stress history invisible to both focusing probes

[Protocol](plan.md) · [Evaluator](check.py) · [Exact log](check.log)

**Result.** Identical elapsed gates on distinct trajectories do not implement an identical spacetime average. Even perfect calibration permits two conserved sources to give all seven identical focusing readings but different scalar averages. The obstruction exists already in the common massless field. A wider common average can be recovered in a calibrated array.

## Records and the proposed inference

Use a flat tetrad with signature −+++, c=1, rest direction v₀=(1,0) and six future null directions vᵢ=(1,±eⱼ), normalized in that frame. Put Cᵢ=Ric(vᵢ,vᵢ). At a single event the opposite pairs cancel mixed terms and

    R = (1/2) Σᵢ₌₁⁶ Cᵢ − 4 C₀.

A pencil launched with zero initial separation and unit opening has Jacobi matrix J(T)=T I−∫₀ᵀ(T−s)s K(s)ds to first order in the tidal matrix K. With screen or rest-space trace, tr K=Cᵢ. Normalize the trace deficit by 6/T³. A launch from b returns

    Wᵢ Cᵢ(b) = ∫₀¹ 6u(1−u) Cᵢ(b+Tu vᵢ) du.

Use infinitesimal opening, linear curvature and calibrated affine lengths. Proper-time and null affine gates must be independently realized. An angular diameter at fixed redshift generally has other terms. We supply the opening, phase, position and tetrad. The readout has the seven endpoint trace deficits alone. Perturbed trajectories change the curvature integrals only at second order. The null screen ambiguity along the tangent drops out. A common clock and choice T=1 still leave the supports of the seven functionals different.

## Conserved counterexamples

Use h=2φ η at linear order, dividing out a common arbitrarily small amplitude. Then

    Ric = −2 Hess φ − η □φ,     R=−6 □φ,
    8πG δT = −2(Hess φ − η □φ).

The source is conserved by commuting derivatives. In a massive Fierz–Pauli equation Glin(H)+m²(H−η tr H)/2 = w 8πG δT, take H=−4w Hess φ/m². It has zero linear curvature and solves the equation because a Hessian is a linear gauge variation for the Einstein operator. This allows an improvement on one site without preparing independent incoming fields. Coupling factors are absorbed into w. No change to the tensor propagator is needed.

On the finite measurement region take φ=A t²+r²(1+B t²), r²=x²+y²+z². Extend with a smooth spacetime cutoff equal to one on an open neighborhood of all paths. Apply the source derivatives **after** extension. The perturbation is compact, has zero integrated energy and momentum on each slice and can have either local sign. Add the same weak, nonnegative stationary dust profile to both cases, with a positive plateau covering the compact support. A sufficiently small perturbation compared to this density preserves strict local energy dominance there. Flat conservation is sufficient at this order. This is an allowed conserved-stress adversary. Preparation by a specified microscopic matter action, stability of the ballast beyond first order and its instrumentation costs remain open. A restriction to pressureless sources would remove the adversary.

For a launch from the origin, m=3T²/10, the mean of t² on each path. The readings and target are

    W₀ C₀ = 6(1+Bm−A)
    Wᵢ Cᵢ = −2(2A+2+12Bm)    for i>0
    W₀ R  = 12A−36(1+Bm).

At A=5/7, B=−20/21, T=1 every increment vanishes against the ballast alone. Yet the scalar increment averaged on the rest path is −120/7. Spatial isotropy on the axis and vanishing Weyl curvature make the endpoint matrix perturbations individually vanish for this launch as well. At T=1/2 the rest increment is 9/7 and each null increment −36/7. This additional gate rejects that family. It fails for the higher polynomial

    φ = 7t²/8 − 25t⁴/56 + r²(1−100t²/21+7t⁴/2).

Both gates now give zero increments, while W₀R at T=1 is −12/7. The evaluator also tests a constant-curvature increment with correct reading 12 and the zero control. During development a putative axis null value −4A omitted −4(1+Bm), its spatial Hessian contribution. The rejected expression is retained as a satisfiable counterexample. Z3 checks two satisfiable witnesses and two exclusions in rational linear arithmetic. SymPy evaluates the actual stress, conservation and integrals.

## Causal matched average

Change the target explicitly to W★R with W★=W₀ W₁ … W₆. Translate the launch point of probe i by the sum of six independent offsets Tuⱼvⱼ, j≠i, using the other six weights. The probe integrates the seventh direction physically. Translation averages commute in the flat evaluator, so each channel now sees W★. Any pointwise linear cancellation, including that of massive spin-two scalar curvature, survives this common spacetime filter. The original W₀R is not recovered.

In these units every translated launch lies in the future cone of the origin. The sampled events end by 7T, with each spatial coordinate bounded by T. A central receiver can collect records by (7+√3)T with prepositioned apparatus, unit signal speed and no processing delay. For a single transient, translated exposures require a distributed array or a justified repeatable preparation. Unknown assignment of affine lengths, alignment errors, missing signals, changing stress histories or clock drift defeat exact matching. These conditions are stronger than knowing causal precedence.

For curvature polynomial through degree three, use two launch nodes (1±1/√5)/2 with equal weights along each translated direction. Each integration has exact moments through degree three. This costs up to 7·2⁶=448 component exposures. Degree five requires at most 7·3⁶=5103 with nodes (1±√(3/7))/2 and 1/2, outer weights 7/30 each and middle weight 8/15. These counts do not include repeated shots to overcome noise. On the first rival extended over this larger region the two rules give 2808/7, the exact new target. For φ=t⁴r² the two-node rule has scalar bias −192/175, removed by the three-node rule. All values are first-order coefficients. A continuum convolution or additional regularity bounds are necessary for general histories. Translation quadrature alone does not establish a realistic detector. Both duration and spatial scales have been supplied, and the same observed records are compatible with a fundamental metric.
