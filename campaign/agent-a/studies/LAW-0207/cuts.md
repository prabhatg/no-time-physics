# What survives a correction to the source?

[Two-body action and signs](action.md) · [Elastic forecast](elastic-plan.md) · [Real forecast](real-plan.md) · [Coupled results](coupled.log) · [Running forecast](running-plan.md) · [Kinetic challenge](window-plan.md)

## Which corrections were calculated?

**Analytical reduction, certified moments.** The [charged reviewer](pair/README.md) derives an elastic production correction H from the same two exchanged vectors. Fix H(0)=0 in the invariant s variable. At t≥4 put β=√(1−4/t). For each vector of mass a use the real subtracted dispersion integral in [elastic.py](pair/elastic.py) and restore the absorptive contribution

    Im H_a = e²(1+β²) log[1+4β²/(a²(1−β²))]/(16πβ).

Add the mass-one term with weight 1/16. Take δρ_f=ρ_f 2 Re H. The alternative |1+H|² is a sensitivity check with only a subset of higher orders. The [interval implementation](dressed.py) splits the principal value into monotone components, covers the β range with 3,072+768+768 cells and checks 1+2 Re H>0 on each. For the shallow .5 case the independent finer grid puts the derivative increment at [.021261,.021405], against d₀=.204684 at U=20. With only elastic corrections the shallow width remains over 1% for U=12,20,36 at Z=0, including the squared variant. The closest .5 linear estimate is about 1.011% at 36. The finite shell crosses 1% at coarse resolution. These are different projections of the same starting dynamics.

The radiating charged cut begins at (2+a)². It is closed at both pole masses but contributes to their normalization. With p,q the outgoing charged momenta and k the vector momentum, use both Dirac external-leg attachments, including the full slash numerators. Apart from i and e wᵢ the amplitude is

    ū(p)[(2p^μ+γ^μ slash k)/D₁ − (2q^μ+slash k γ^μ)/D₂] γ₅ v(q),
    D₁=2p·k+a²,   D₂=2q·k+a².

Contraction with k gives 1−1. Write s=(p+q+k)², v=(p+q)², t=a², u=(s−v+t)/2, λ=4(u²−st), z²=(1−4/v)λ/(4u²). Then D₁,₂=u(1±z cos θ) up to an angle reflection. With I=atanh(z)/z and J=(I+1/(1−z²))/2, integrating the [exact spin trace](trace.log) over d cos θ/2 gives

    S = 8(2u²+2uv+v(v−t)) I/u² − 16(t+2)s J/u².
    ρ₃(s) = Σᵢ e²wᵢ²/(256π⁴) ∫₄^((√s−aᵢ)²) dv √λ √(1−4/v) S/s.

The normalization follows from ds_pair/(2π) times the two integrated phase spaces and the optical factor 1/(2π). For each vector the term vanishes below its threshold. [Real integration](real.py) uses a 160×160 interval partition in total energy and linearly mapped v, with analytic endpoint bounds and the nonnegative spin sum. [Independent matrices](realcheck/README.md) reproduce 30 exact traces, and all three physical polarizations numerically. In particular, removing the longitudinal polarization just because the current is conserved would be wrong. The independently integrated shallow derivative for .5 is .00015456549 plus .00002160536/16 for the heavy mode. It is smaller than the elastic shift.

## From a real cut to a complex uncertainty interval

**Certified for this prescription.** With δρ=δρ_f+ρ₃ and δ=s−n, mass calibration removes the constant term. Add

    δΠ(s)−δΠ(n)=Σ_{k=0}^3 δ^(k+1) ∫δρ(t)dt/(t−n)^(k+2) + remainder.

For x=|δ|/(4−n)<.02 and D=∫|δρ|dt/(t−n)² bounded by the sum of absolute-component bounds, geometric tails in the value and derivative are at most D|δ|x⁴/(1−x) and D x⁴(5−4x)/(1−x)². This uses only the charged threshold. The already open two-vector cut is continued exactly. [Coupled solver](coupled.py) checks the disk contraction with interval coefficients throughout. Every reported box is local. The ratio uses the nominal calibrated gap 2−m. Results below are rounded outward in percent.

| m | μ | Γ/gap, Z=0 | Γ/gap, Z=.04 | 1% decision |
|---|---|---|---|---|
| 1.50 | .50 | .01453–.01456% | .00594–.00595% | both pass |
| 1.50 | .25 | .02763–.02778% | .01137–.01139% | both pass |
| 1.99 | .50 | 1.05150–1.05276% | .89359–.89450% | fail, pass |
| 1.99 | .25 | 1.25824–1.26144% | 1.07797–1.08032% | both fail |

For m=1.99, μ=.5, Z=0, M−m lies in [3.1858,9.4289]×10⁻⁸, Γ in [.000105150859,.000105275720], and R in [4.41827,4.42289]+i[.011047,.011136]. The residual interval overestimates the actual variation because correlations are lost. It omits uncertainty from missing physics. The [log](coupled.log) uses 10⁻¹² ticks with mass tag 100m, reciprocal μ, prescription 1 linear or 2 squared, and flag 1 for Z=.04. Paired endpoints give M−m, Γ, Γ/gap, Re R, Im R, |1−d₀R| and the error retaining only the original two-body derivative. Moving rows give Re E and Γ_P. The [real moments](real.log) use 10⁻¹⁴ ticks, four coefficients and an absolute bound, before heavy weighting.

**Stability and a discriminator.** For s≤0 the physical derivative is strictly positive. At zero the charged correction to the subtracted inverse is bounded in magnitude by n(1−n/U)D since (t−n)/t≤1−n/U. [Window check](window.log) retains the first inconclusive bound nD and verifies F(0)<0 even before adding −Zn. Thus no physical spacelike pole in these cases. With Z=.01 the .5 shallow ratio still exceeds 1.007%, while at .02 it lies between .9661% and .9672%. With μ=.25 the .05 ratio exceeds 1.0407% and the .07 ratio is below .9753%. These are sampled alternatives. No monotonicity theorem is needed. The .02 model predicts opposite decisions when changing the mediator with the kinetic term held fixed. The freedom could be constrained by absolute spacelike measurements under [specified calibration conditions](rival/README.md).

## Running triangle rather than a fixed local coefficient

**Numerical follow-up.** Use the same Dirac form factor at both depths. For external masses a,b, put r=4/(1−β²), λ=(r−A)(r−B). Cutting the two fermions leaves the angular propagator proportional to 1/(r−a²−b²−β√λ cos θ). Its integral supplies the logarithm in

    H(β)=r/√λ log[(r−a²−b²+β√λ)/(r−a²−b²−β√λ)].
    C(s)/(e²wᵢwⱼ/(2π²))=∫₀¹ 2β H(β) dβ/(4−s+sβ²).

Here H is a triangle kernel distinct from the production correction. Use unsubtracted dispersion and check it against the simplex at each calibration. For real s>4 subtract β₀H(β₀) in the numerator, β₀=√(1−4/s), restoring H(β₀)[−2 atanh β₀+iπ]/s. Use |C|² there. From A to 4 integrate C² on a contour dipping below the open pole, t=A+(4−A)[y−4iηy(1−y)], y=sin²θ. Closed channels retain the real path. Keep the same free or central charged moments and only refit the real constant.

[Results](running.log) for shallow .5 give a vector contribution to c of .00017576835 versus .00041679920 local, Γ/gap=1.0519305% with central linear and real moments, and R≈4.41974+.00824i. For .25 the ratio is 1.2595434%. The deep values are .01454% and .02769%. The .25 shallow calculation at 96 nodes misses an optical check by 3.27×10⁻⁹ against tolerance 2×10⁻⁹. Both 192 and 384 nodes pass, with absolute ratio drift below 10⁻¹¹ across all panels. The last five columns of each data row give the vector subtraction, M−m, Γ/gap, Re R and Im R. This is a convergence check on a truncation. It does not certify the running case or control missing two-loop corrections to C, crossed off-shell exchange, other cuts or local operators.
