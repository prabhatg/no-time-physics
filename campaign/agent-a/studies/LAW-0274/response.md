# A finite response that survives five adjustable coefficients

[Protocol](plan.md) · [Derivation checks](response.py) · [Intervals](response.log) · [Lean](Sunset.lean) · [Independent spectra](rival/README.md)

## What gravity can discard

There are three different questions. What is the constant part of the matter vacuum energy? What is its derivative at zero with respect to the dimensionless source z? What finite changes remain after matching? The first can shift the cosmological constant. The second enters the matter curvature test of [LAW-0266](../LAW-0266/matching.md), R=19817.32 GeV⁴. A constant contributes exactly zero to it. Even a determinant proportional to z² log z has zero first derivative at zero. But a soft scalar mass can turn on a term proportional to m² times a soft squared mass. A constant subtraction cannot remove that response.

At 173 GeV a unit m⁴/(16π²) estimate gives 286.23 R before multiplicities and logs. A spectator with fixed mass and zero source coupling is a counterexample to a universal mass-only claim, in all three frameworks. Charge alone cannot force a direct coupling. This statement concerns the isolated term, allowing indirect couplings elsewhere. The actual leading-log term under the [parent assumptions](../LAW-0273/bridge.md) crosses R at QGₘ≈4142.34 GeV² (equal masses 64.36 GeV). Arb bounds the coefficient and Lean proves the sufficient condition QGₘ≥4160. U and C remove the source and have no such budget. Restoring the source in U would restore this problem.

## Project the gauge interaction out of the action

Work in natural units with a background held by an external source, z=|Φ|²/f² defined via the Dirac threshold. Take one vectorlike pair of representation dimension d and Casimir C, a Dirac fermion and two complex scalars with common squared mass t=xz, x=m². Use unbroken gauge symmetry, no scalar mixing, no auxiliary background, vanishing other soft masses at zeroth order. Compare Majorana squared masses y=Gₘ² and 0 at fixed matter parameters. Extract only the order g² part. The corresponding reference at zero mass is a hypothetical control.

Use [Martin, hep-ph/0111209](https://arxiv.org/pdf/hep-ph/0111209), equations 2.19–21, 2.27, 4.4 and 4.14, with subtracted sunset I. Only the fermion-fermion-scalar graph changes with both t and y. Mass-flip terms cancel for degenerate real and imaginary scalar components. Pure gauge/gaugino terms have no t. The vertex √2 g splits into two real vertices of magnitude g times the generator. The two fermion orderings cancel the 1/2 symmetry factor and there are two chiral fields. Hence

    f_FFS(t,y,t) = J(t,y) − J(t,t) − J(y,t) + y I(t,t,y)
    W = c y I(t,t,y),    c = 4 d C g²/(16π²)².

Allow the five functions 1, z, z², z log z, z² log z as arbitrary nuisances. These include changing the subtraction scale and a first order shift of a scalar soft mass in a one-loop determinant. The order coordinate is fixed. General nonlinear field redefinitions or new spectra could change the test.

## Integral identity and strict sign (analytic)

Write D=z∂z. Then H=z⁻¹D(D−1)²(D−2)W=D(z² W'''). Use the frozen A(h)=−∫₀¹ p^(−3/2)H(hp)dp and F=2A(1/2)−A(1). The first four nuisances have H=0. The fifth has H=2z and drops out of F.

For clarity evaluate H and F on I itself and divide by x. The massless-y value I(t,t,0)=t(−log²(t/μ²)+4log(t/μ²)−5) gives H/x=2. Subtract it before differentiating the massive result. In Euclidean momentum the equal-mass bubble has finite part −∫₀¹ dξ log[(t+ξ(1−ξ)q²)/μ²]. The changed propagator is −y/[q²(q²+y)]. Subtractions from the two mixed subgraphs multiplying the same t tadpole are identical. The changed bubble counterterm multiplies a t-independent tadpole. Overall local terms vanish after three derivatives. The radial measure q²d(q²), in loop units, thus gives the convergent difference

    t² ∂t³ (I_y−I_0) = 2 ∫₀∞ r J₃(u)/(u+r) du,
    J₃(u) = ∫₀¹ [1+ξ(1−ξ)u]⁻³ dξ,    r=y/t,    u=q²/t.
    H[I]/x = 2 ∫₀∞ [1−rs J₃(rs)]/(1+s)² ds.

Here D differentiates at fixed y before putting u=rs. For k=√(u/(4+u)), d₀=1−k² and L=atanh k, direct integration and differentiation give

    u J₃(u) = k² [1+3d₀/2+3d₀²L/(2k)],
    ∫₀ᵘ (1−vJ₃(v)) dv/√v = 2k√d₀ + 2d₀^(3/2)L = √u b(u),
    b(u)=d₀+d₀²L/k,   4/(4+u) ≤ b(u) ≤ 8/(4+u).

The primitive vanishes at both endpoints. The bound follows from 0≤L≤k/d₀. The integrand in the primitive is absolutely integrable (the numerator is bounded at zero and O(1/v) at infinity). Hence substitution v=ys/(xhp) and exchange of integrals are justified by a constant times s^(−1/2)/(1+s)². The minus sign of A converts the upper tail to the lower primitive. With r₀=y/x,

    A[I](h)/x = 2 ∫₀∞ b(r₀s/h)/(1+s)² ds,
    F[W] = 2 c x y ∫₀∞ K(s)b(r₀s) ds,
    K(s) = 1/(1+s/2)² − 1/(1+s)² > 0 for s>0.

This is the sign result. It needs the whole contrast. H alone goes negative between r=4.01 and 40. A control with six readings at z=2⁻ⁱ and weights (−1,13,−64,148,−160,64) also kills the five nuisances but changes sign between .1 and 1. Direct polylog evaluations reproduce H to 1e−10 across seven cases on both sides of the discriminant and check scale invariance at μ²/x=1 and 37. This is a numerical check, independent of using the positive primitive.

## Bounds and decoupling

The integrals of K, K/s and K restricted to [1,2] are 1, log 2 and 1/6. Hence

    2/[3(2+r₀)] ≤ F[W]/(cxy) ≤ min(4,16 log(2)/r₀).

At large r₀, r₀ b(r₀s) tends to 4/s, bounded by 8/s. Thus F tends to 8 c x² log 2 at fixed x. Increasing the gaugino mass indefinitely no longer increases this response without limit. Removing p<ε changes the normalized result by at most 16 log(2)√ε/r₀ by rescaling p. For x=(30 TeV)², y=(280 TeV)², d=12, C=3/4 and g²=.1, ε=1e−8 costs less than .020%. The Arb interval at zero cutoff is [6.5351,6.5404]×10¹⁴ GeV⁴. This exceeds 3.29×10¹⁰ R yet is only about 1.70×10⁻⁵ of the separate cold comparison P=3.85012×10¹⁹ GeV⁴. This is a conservative normalization example, without a claim of a crossing at these exact masses.

For the interval, b decreases since d₀²/(1−k²v²) increases with d₀ for v∈[0,1] and L/k=∫₀¹dv/(1−k²v²). Bound b by endpoint values on 8192 cells in w=s/(1+s). The integral of K up to w is w²/(2−w). No quadrature error beyond these endpoint bounds is assumed.

For the parent one-loop crossing with two possibly different Q masses, let xᵢ=mᵢ²≥Z², Z=91.19 GeV. Use the common heavier gaugino and the lesser Casimir. The lower kernel is proportional to y xᵢ²/(xᵢ+ys/4), convex and increasing in xᵢ. The exact Jensen numerator and monotonicity are checked in Lean. Thus we may use x=√(x₁x₂) and the combined d=12. Set a=xy. Then

    F ≥ 8 c ∫ K(s) / (4/a+s/x²) ds.

Use a≥1649677² GeV⁴ and x≥Z² simultaneously by monotonicity. At these lower limits h=4x²/a. The integral of 1/[(s+b)²(s+h)] is log(b/h)/(b−h)²−1/[b(b−h)]. Combining b=2 and 1 gives **F>2.7900 R** (Arb), conditional on the parent crossing and this isolated perturbative coefficient. R is a unit here. There is no derived constraint F≤R.

## Falsification and limits

A local λz³ adds 4λ to F. It can erase the whole signal. Other soft interactions, kinetic matching, running and higher orders require independent constraints. The expansion near the origin is especially nonuniform if a loop shift of order g² y/(16π²) exceeds xz. It would require mass matching or resummation to use the physical spectrum there. The proof concerns a coefficient at fixed positive background followed by integration. It gives neither an all-orders measurement nor a vacuum-energy exclusion. A clamped-source free-energy experiment would require a separately calibrated mass coordinate, force readings across amplitudes and control of the gaugino sector. No such laboratory control is demonstrated. See the [static twins](rival/README.md) and the [Dirac challenge](dirac/README.md).
