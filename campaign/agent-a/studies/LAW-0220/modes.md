# Why the transform needs a different iteration

[Forecast](resum-plan.md) · [Smooth seed](smooth-plan.md) · [Lean inequalities](Modes.lean) · [Lean limits](Repair.lean) · [Independent mode test](landau/README.md) · [Arb and Z3](magnet.log)

## From transverse kernels to all levels

**A.** Put Q=k²+p_parallel² with real Laplace frequency k>0. For b>0 let λ=Q+t+(2n+1)b at Landau level n≥0. In the symmetric gauge the transverse spectral projections have generating kernel for 0≤r<1

    K(r)= U b/[2π(1−r)] exp[−bz(1+r)/(4(1−r))].

One verification is to compose the Gaussians. For unnormalized U exp(−A z), U exp(−B z) the result is U π/(A+B) times exp[−z(AB+b²/16)/(A+B)] by completing the two squares with the triangular phase. Thus K(r)K(s)=K(rs). At r approaching 1 the kernel is an approximate identity. Differentiation gives H_perp K(r)=b(1+2r ∂r)K(r) using the operator in the [mode test](landau/README.md). Expanding in r gives orthogonal projections and their energies. In particular the multiplier of U exp[−z/(4s)−cz]/(4πs) is

    (1+4cs−bs)ⁿ/(1+4cs+bs)^(n+1).

This follows by matching the Gaussian to K(r) with r the ratio of numerator and denominator bases, also valid for −1<r<0 by its power series. For a free retarded chord of squared mass m, Laplace and longitudinal transformation gives that transverse Gaussian with c=0 integrated against exp[−(Q+m)s] ds. The transformation holds pointwise off the transverse diagonal for fixed transverse displacement, so m=t+az can be inserted before integration. Absolute convergence for positive k follows also from the cone and the polynomial bound on the free interior.

**C.** For the bare sheet W take c=t=0 in this transform. The ratio 1−λ w_n of successive residual corrections at b=240,t=0 is −1.2161 and +2.2945 for n=0,1 at Q=24, and −1.0289 and +1.8383 at Q=32. The magnitudes increase with t in both modes. Even the two-term n=0 inverse w₀(2−λ w₀) is negative there. Compact time convergence cannot license termwise infinite-time integration.

## A control that fails as an event rule

**A/C.** Multiply W by exp(−bz/4), so c=b/4. Its multiplier is the integral of exp(−Qs)/(1+2bs)^(n+1), equal to E[1/(Q+2bX)] for X of gamma shape n+1 and unit rate by elementary integration. Restrict Q≥24, 0<b/Q≤10 and 0≤t≤1. Jensen gives λw≥1/2. For n≥1 apply concavity of x/(Qx+2b) to 1/X of mean 1/n. Then λw≤1+1/(2n)+1/24. For n=0, (Q+b)w integrates exp(−x)/(1−u+2ux) with u=b/(Q+b) in [0,10/11]. Convexity in u puts the maximum at one of the endpoints. The zero endpoint gives 1. At the other split at x=1, bounding the exponential by one below and the denominator by its value at one from below above. Adding t w gives at most 11 ln(21)/20+11 exp(−1)/21+1/24<1.91. Thus a step .8 suffices for contraction ≤.6.

But differentiating the modified sheet gives a term −2bz exp(−bz/4) δ′₊(σ)/(2π) times U. Test away from the axis and apex with a fixed positive patch times a bounded smooth φ(σ/h) supported in |σ|≤h, φ(0)=0, φ′(0)=1, compensating U. The response grows as 1/h. Exact null sites see zero. On the [chart](../LAW-0217/intensity.md), the Palm mean count of non-null partners in this strip is O(h). Indeed for lift heights l,c the divisor sum up to H=lc h/2 is bounded by ζ(4)ζ(2)H by summing the divisor majorant first. The bounded patch integral on each sheet, partner factor c²w(c)/l and root density proportional to l³w(l) then need only finite intensity. Independent Poisson sites also contribute O(h). The probability of any usable site is O(h). Cauchy therefore requires second moment Ω(h⁻³) for an unbiased linear estimate using actual endpoint test values only, with no derivative access. This is a cost of representing that residual, even if the final answer is regular.

## Uniform repair with no sheet derivative

**A/P/C.** The [smooth starting kernel](field.md) uses c=as, a=b²/12. With y=bs, η=(Q+t)/b,

    b P_n = ∫₀^∞ exp(−ηy) r(y)ⁿ dy/d(y),
    d(y)=1+y+y²/3,   e(y)=1−y+y²/3,   r=e/d.

[Modes.lean](Modes.lean) proves positivity and the following log inequalities by derivative comparison. On y≥0, log d≤y and log r≥−2y. Thus the integrand dominates exp[−(η+2n+1)y]. On [0,√3], log d≥y/2 and log r≤−y. Reflection y↦3/y preserves r and |dy|/d. The exponential decreases on reflection from that small interval to the tail. Hence for every cutoff R≥2 the integral through R is bounded above by twice the integral through R of exp[−(η+n+1/2)y]. Continuity and monotone bounded integrals give convergence. [Repair.integrate](Repair.lean) proves the limiting comparison given these finite inequalities. Consequently

    1 ≤ λ P_n ≤ 2(η+2n+1)/(η+n+1/2) ≤ 4.

At b=0 the starting kernel is exact. The transformed residual is E_n=λ P_n−1 by differentiating the retarded distribution including the source. Starting at X₀=0 iterate

    X_next = X + (2/5)[P_n − (1+E_n)X].

The error multiplier 1−(2/5)λP_n has modulus ≤3/5 by Lean and Z3. [Modes.iterate](Modes.lean) gives relative error ≤(3/5)¹⁰<.00605 after ten steps for every mode. Positive mass integration preserves the relative bound, including for J on each level. Subtracting from M₁ gives an absolute bound .00605 J on the assumed inverse. No uniform relative bound on a difference near a zero is inferred.

The transform proof concerns the deterministic continuum response at real positive Laplace frequency. It gives neither a uniformly good truncation in real time nor a positive quantum state on one order. The projection kernel, Gaussian integration, reflection substitution and correspondence to the physical operator are analytic steps outside Lean.
