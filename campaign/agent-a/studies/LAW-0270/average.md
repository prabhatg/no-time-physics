# What the pair average proves

[Lean](Sphere.lean) · [Axioms](Sphere.log) · [Centre proof](Center.lean) · [Parent amplitudes](../LAW-0269/pair.md)

For the selected equal-frequency opposite-pair amplitude use the real two-dimensional transverse matrices Mᵢ=2eᵢeᵢᵀ−3I, where eᵢ is the normalized projection of incident axis i perpendicular to the outgoing direction. The common amplitude factor is removed. The diagonal inner product is 10 and the cross product is 6+4(eᵢ·eⱼ)². For two orthogonal axes and direction cosines x,y,z, the squared projected overlap is x²y²/[(1−x²)(1−y²)]. Poles have zero angular measure.

Use the normalized spherical chart z=|cos θ| uniform on [0,1], t=tan(2φ) with density 1/[π(1+t²)]. Then x²y²=(1−z²)²t²/[4(1+t²)]. Lean reduces the cross term divided by 1+t² to

    10 K₁(t) − 4 w K_w(t),    K_b(t)=b/(b²+t²),    w=2z/(1+z²).

The only azimuth rules used are linearity and ∫ K_b dt/π=1 for b>0 (substitute t=b tan u). Interpret the linear functional on the integrable span, extended linearly outside it if needed. LogArea defines L on [1,∞) by L(1)=0 and the lower and upper rectangles for the area of 1/x on every interval. Natural log satisfies these by monotonicity. For any right-polar partition with mesh δ, Lean bounds the cross coefficient error relative to 10−4L(2) by 20δ, constructs arbitrarily fine meshes and proves the unique integral for complex inputs uᵢ split into real and imaginary parts

    ⟨‖Σ uᵢ Mᵢ‖²⟩ = 4 ln(2) Σ |uᵢ|² + (10−4 ln(2)) |Σ uᵢ|².

This is a conditional proof via a chart and area characterization. The geometric chart, normalized Cauchy integral, identification with the usual log and derivation of the physical matrix elements are supplied outside Lean. The angular coefficient itself is derived. The independent general-centre proof rechecks the parent argument. On the positive ray a nonnegative pointwise gap on [0,3/2] forces the constant centre c=1. That uniqueness does not range over variable centres or average-only conditions.
