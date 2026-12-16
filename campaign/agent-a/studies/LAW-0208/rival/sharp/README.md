# The closing-edge bracket at twelve decimal places

**Certified continuum bounds.** For the historical six-node test the infimum of Γ/gap lies in **[.01077393960991, .01077393961003]**. This is the old e²≈.499698, positive ordered-pair spectrum and free projected normalization of [LAW-0207](../../../LAW-0207/sharp/README.md). It is separate from the screened-line test at the new coupling. [Agent B #451](https://github.com/prabhatg/no-time-physics/pull/451) proposed u=2.212892. The witness is confirmed to the stated useful precision, with the last digits updated by interval evaluation. No exact optimizer is claimed.

[Forecast](plan.md) · [Envelope](close.py) · [Results](close.log)

## Proof

Retain a=.25, m=1.99, n=m², b=(m−.5)², c=(m+.5)², Δ=4W−D for W=17/16 and D=6435/1600. Define the normalized pair cost f as in the historical test, divided by its value at (a,a). For the upper bound use the old positive two-atom formula on a and p=2.212892 with both constraints saturated. The resulting dimensionless integral is .9964488996133864….

For a lower target V=.996448899603 define on y≤2

    H(y)=Δ/(4−y),   L(y)=W−H(y),
    h(y)=[V−L(y)²]/[2 L(y) H(y)].

The purpose of this construction is to make a collapsed light plus heavy pair give V after replacing the mixed cost by h. Its derivative is

    h′(y) = (W²−V)/(2WΔ) + VΔ/[2 W³(4−y−Δ/W)²] > 1/4.

So h is increasing and convex, even for negative y. The key bound is f(a,u)≥h(1/u) for u≥.5. For u≥2.218 this follows from h(1/2.218)<0. Up to that point write J=(b−a)(c−a), λ=(b−u)(c−u)/J and R(u)=C(a,u)²/C(a,a)² for the triangle C. The function R increases and is convex by the positive inverse-linear integrand on the open domain, followed by squaring. Endpoint positivity follows by raising u to b, at which the Feynman quadratic is bounded by the variance n/4. Then f(a,u)=R(u) λ^(3/2).

Use lower bounds for R equal to 1 up to u=2, the rounded-down value R(2) on [2,2.18], and a secant construction thereafter. Extend the secant through p−10⁻¹² and p **outside** its defining interval. Use the lower endpoint value within. Round the intercept down and the slope outward in the appropriate direction. Exact real-root counts and a positive endpoint sign certify that the squared lower estimate exceeds h² on each tested interval. The reduced rational denominator cannot vanish there because u>0 and W(4−1/u)>Δ. The [evaluator](close.py) checks these interval boundaries and estimates with the inherited triangle and phase code.

For a low leg t∈[.25,.5] the phase loss when moving a to t is at most (4−1/t)/5 using these same R lower functions. Their maxima are 1 up to u=2 and below 3 above it. On a range [x,z] the maximum absolute phase derivative before closure is at most 3 Rmax(n+z−a)√[(b−x)(c−x)/J³]. The verifier checks this is below 8/5 and 4−1/t≥8(t−a). The closed continuation contributes zero. Use the argument twice for low-low pairs.

Pad missing weight at infinity. Let H be the weight above .5, L=W−H and X=∫low (4−1/t)dν. Then H≤Δ/2. For H>0 the mean of 1/u on the high portion is at least y₀+X/H, where y₀=4−Δ/H. By Jensen's inequality and h′>1/4, dropping high-high pairs gives

    ∫∫ f ≥ L² + 2LH h(y₀) + (L/2−2W/5)X ≥ V.

Indeed L≥W−Δ/2 makes the coefficient positive, and H(y₀)=H. For H=0 the same limit holds, or use W²−2WΔ/5>V directly. The lower and upper rates are converted to ticks of 10⁻¹⁴ of the gap with the old 6, 10 and 14 node normalizations. These are conditional mathematical statements, independent of physical uncertainties. The historical Lean and Z3 controls are replayed. The new proof uses exact symbolic identities, polynomial root counts and Arb enclosures, with the continuous measure argument outside Lean.
