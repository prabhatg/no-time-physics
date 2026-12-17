# What a positive local scale law can do

[Plan after review 467](local-plan.md) · [Cone extension](cone-plan.md) · [Lean](Local.lean) · [Arb scores](scale.log) · [Loop](loop/README.md)

## The missing coefficient measures exactly the null sheet

**Analytical reduction with Lean limits.** Keep the [LAW-0215 hypothesis](../LAW-0215/links.md) of a common scalar and transverse traceless retarded inverse on flat 3+1 spacetime with the Planck prefactor on the latter. Write Q for squared Laplace frequency on the time axis (equivalently the positive spacelike argument by continuation), μ=dS/B the positive compact stress law, M_j=∫t^j dμ, B=8 ln(2)/3, M_P²=B/(2π). The desired inverse is H_g=M₁−J with J=∫t²/(Q+t)dμ. For the unchanged 91 groups M₂/2=.032523279485. The inference from the determinant, the absence of other contacts, the identification of the two spin responses, the metric used to compare probes and the physical rate are supplied. A doubled linear functional pairing each difference field with H_ret on its average field implements this response. No nonlinear backreaction is assumed.

Consider **any** Lorentz-invariant mean displacement measure of a strict causal row, with locally finite absolute mean variation, no point contact at zero and absolute integrability against exp(−√Q₀ τ) for some Q₀>0. Signs and nonlocal preparation are permitted. Let this row represent J. Disintegrate by squared interval s=τ²−|x|² into sheets θ(τ)δ(x²−s)d⁴x with radial measure ν(ds). One justification for signed measures is to disintegrate the positive and negative parts after local normalization. Weight by a strictly positive integrable damping to obtain finite conditional measures, then undo the weight. Uniqueness of disintegration applied to a countable dense subgroup and continuity on compact tests give conditional invariance almost everywhere. Each nonzero sheet is homogeneous and its invariant measure is unique up to scale. The origin is removed. A compact patch crossing the cone away from its tip has sheet mass bounded below near s=0, so the absolute radial mass there is finite.

By the [radial transform](../LAW-0215/links.md),

    Q J(Q)=2π ∫ b(√(Qs)) dν(s),   b(z)=z K₁(z),   b(0)=1.

The equivalent integral b(z)=∫₀^∞ exp(−y−z²/(4y))dy decreases to zero. For Q≥Q₀ the damped absolute transform gives domination. [Cone.extract and detector](Cone.lean) prove the resulting real-frequency limit and its two-frequency consequence

    lim Q[H(2Q)−H(Q)] = π ν({0}).

Therefore the needed coefficient is **ν({0})=M₂/(2π)**. No bounded Palm density or second moment is needed. Singular timelike shells accumulating at zero cannot substitute under these assumptions. If the process has almost surely no exactly null pairs, the mean on that set vanishes ([Cone.absent](Cone.lean)). This includes Poisson orders at every finite intensity by the diffuse pair law, and any thinning confined to their sites. Distributional derivatives, nonintegrable cancellations, averaging only after a singular continuum limit, or actual null pairs require other tests.

In 1+1 dimensions a constant density on the cone interior already has transform 2/Q. Weight every strict causal predecessor by 1/(2n) at Poisson intensity n. In null coordinates the m-hop mean is θ₊(σ) σ^(m−1)/[2·4^(m−1)((m−1)!)²], by integrating ordered simplices in both coordinates with Jacobian 1/2. At squared separation 4 the first three values are 1/2, 1/2 and 1/8. This exact positive control needs neither null pairs nor variable spacing.

## The ergodic alternative

Use homogeneous Poisson intensity n=a⁻⁴. At each destination draw r⁴ uniformly on [a⁴,ε⁴], a=ε/2, independently. This realizes p(r)=4r³/(ε⁴−a⁴) **per event as an interaction scale**. The physical point density remains n. To implement it on the order take j interior events and set

    h=(a/r)⁴,     L_yx=√(nh)/(2π√6 n) · (1−h)^j.

For j=0 the last factor is one. This is the conditional expectation of independently retaining each interior event with probability h and demanding an empty retained interval. All bare weights are nonnegative. Only the local mark, the order interval and the supplied normalization enter. Independent marking preserves translation mixing, hence ergodicity, and Lorentz invariance in law. Counts are Poisson in ordinary windows, independent on disjoint sets. In a bounded past window of volume V the absolute row is bounded by N/(2π√(6n)) so its second moment is at most [(nV)²+nV]/(24π²n). Each fixed power is bounded by a polynomial in N. The observer has no derivatives of the external volume.

**Could r be derived from this unmarked neighborhood?** No measurable scalar of the entire unmarked Poisson order rooted at an event can have this nondegenerate law if it is Lorentz invariant. Under the Palm law the other points are ordinary Poisson. A sequence of boosts to infinite rapidity moves any bounded evaluation region to vanishing intersection volume with another fixed bounded region, by contracting one null coordinate. The Poisson restrictions then become independent up to a vanishing probability of a shared point. Approximate measurable events by bounded-window events to obtain mixing. A boost-invariant event has probability zero or one by [Local.zeroOne](Local.lean). Apply this to every rational threshold. The same argument conditional on the root's own independent mark rules out recovering extra randomness from the rest. A specified finite diamond, matter frame or independent local mark supplies extra information. This exclusion is specific to the Poisson law.

## One, two and three hops

Under Poisson insertion, consecutive intervals are disjoint and successive receiving vertices are distinct. The other inserted vertices never lie inside a hop. Therefore the joint displacement measure of an ordered m-hop path at a typical site is exactly the product of the one-hop measures. This also permits fixed intermediate test functions and ordered external transport along the path. Retracing, two different paths in a squared intensity, and dynamical fields correlated with the order need separate correlations.

The first mean density is θ₊(σ) E_r[exp(−πσ²/(24r⁴))/(2π√6 r²)]. The next two are its self-convolutions of orders two and three. Their normalized transforms are F, F², F³. In tower units put x=Qε², k=√(2π/3), α=r²/ε², U half Gaussian with density 2 exp(−u²)/√π, Y unit exponential, all independent. Then [the link integral](../LAW-0215/links.md) gives

    Q E L=F(x)=E exp(−x αU/(kY)).

As ε→0 the one-step mean converges as a measure on compact windows to δ₊(σ)/(2π) by the Gaussian approximate identity in σ. Causality bounds every intermediate depth in a bounded observation diamond, so the product measures converge on compact tests for fixed m. The second and third convolution limits are θ₊(σ)/(8π) and θ₊(σ) σ/(64π). There is no repeated collinear delta at any stage. The continuum two-step signal occupies the cone interior.

| ε | n | F at Q=1 | Two | Three |
|---:|---:|---:|---:|---:|
| 1 | 16 | .636362 | .404957 | .257699 |
| .5 | 256 | .836209 | .699246 | .584715 |
| .25 | 4096 | .937632 | .879154 | .824322 |

**Arb.** [scale.py](scale.py) averages the [parent series](../LAW-0215/cut/README.md) over α with density 2α/(1−1/16) on [1/4,1], using its powers and log moments. For the tested q=4x/k below 100 and |log q|<60, the bracket in the integrated series is bounded by 70j for j≥201. The two-step coefficient ratio 1/[32j(j+1)(j+2)] makes twice the first two omitted majorants sufficient. [All probes](scale.log).

## A density threshold for gravity

For the massive response use K=−∫t²L(I+tL)⁻¹dμ and H=M₁I+K. This is the same random strictly causal matrix through successive applications. On finite intervals nilpotence suffices. In a sufficiently damped cone the absolute chain sum converges by the unit upper bound on F and bounded t. Independence along consecutive segments gives both the averaged resolvent and every fixed power of K by convolution. Elsewhere use analytic continuation. A mass insertion carries the usual alternating sign. Positivity here concerns bare light propagation and positive spectral input. The averaged inverse is

    H(Q)=∫ Q t/(Q+t F(x)) dμ.

For Q→∞ along any sequence with Qε²→x in [0,∞], the normalized ratio of the two-frequency limit to M₂/2 is

    2F(x)−F(2x)=1−E[(1−exp(−x αU/(kY)))²].

[Local.continuum](Local.lean) proves the exchange of limit and spectral integration given the scalar limits. Local.loss and gap prove the square identity and strict deficit. At infinity F vanishes. Since the deficit increases strictly from zero to one, **exact recovery requires and suffices that n/Q²→∞** for the chosen fixed band ratio. This threshold applies to the high-frequency coefficient, with no claim to convergence of all physical observables.

At small x substitute Y=xαU/(kz). The loss divided by x increases as x decreases to E[αU/k]∫₀^∞(1−e^(−z))² dz/z². Integration by parts followed by integrating exp(−tz) for 1≤t≤2 gives 2 ln 2 for the integral. Eα=.7. The slope is .37831124763. Thus the asymptotic density threshold for small fractional deficit δ scales as n/Q² ∼ 2.2899104/δ². Direct Arb bisection gives

| Allowed loss in limiting coefficient | Largest x | Minimum n/Q² |
|---:|---:|---:|
| 10% | .33914678 | 139.106 |
| 1% | .02749624 | 21,162.81 |
| .1% | .00265871 | 2,263,489 |

These are dimensionless model costs, not a determination of the physical density. The [spectral and loop audit](loop/README.md) still finds unstable poles at each tested finite spacing. Taking arbitrarily large densities changes the physical hypothesis and sends ordinary counts and their variance to infinity at fixed volume.
