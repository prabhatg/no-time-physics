# A finite null pulse and the missing stress

[Protocol](plan.md) · [Lean](Flux.lean) · [Algebra and solver](checks.py) · [Outputs](checks.log) · [Bound protocol](bound-plan.md) · [Enclosures](bound.py) · [Values](bound.log)

## One local action

Follow the [LAW-0223 derivation](../LAW-0223/matter/README.md). Take Einstein gravity with the focusing sign Rₓₓ=8πGTₓₓ on null radiation, two independent Maxwell terms −F²/4 and −C²/4, and two scalar test actions |Dφ|²−m²|φ|² with charges 0 and q under F only. Set c=ℏ=1 and measure coordinates in inverse mass units. Absorb q/m into both transverse potentials and use K=8πGm²/q². The normalization of the invisible Maxwell kinetic term is fixed. The scalar source, orientation, charge, mass and phase standards are external inputs.

In 3+1 dimensions take ds²=a(x)²(2 dx dy−dz⊥²), signature +−−−. Only the transverse potentials B(x), C(x) vary. The null inverse metric moves the x index to y in the divergence, so arbitrary such profiles obey the source-free Maxwell equations in the patch. Both stresses are conserved. With b=1/a the source equation is 2b″/b³=K(|B′|²+|C′|²). The preparation has a(0)=1, a′(0)=0 in **both** settings. Use a=1−s x², 0≤x≤d. Then 2b″/b³=2(2a′²−aa″)=4s+12s²x². This is a family of solutions with prescribed incident fields. It does not derive Einstein dynamics. The fields may extend indefinitely transverse to the patch. Separate patches require fresh characteristic data. Positive null focusing prevents a passive reset of b′.

Write z=x/d, t=sd², S(z)=4t+12t²z². In z coordinates the equation becomes K(|B_z|²+|C_z|²)=S(z), where subscripts denote derivatives. The chart width d is common across settings. Restrict 0≤t≤1/4. In the programmed model take C′ of constant squared norm H and

    B(x) = (√(4s/K−H) x, √(3/K) s x²),     0≤K H≤4s.

The reader is told the functional prescription, not its coefficients. The evaluator sets K=1, H=1/2 and s=1/4 or 3/4. A source that hands over calibrated absolute fields would provide additional data.

## What the reader sees

The Poisson diamond with tips (0,0,0), (d,Y,0) has mean ρπ(2dY)²W(t)/24. Put h(z)=(1−tz²)⁴ and W(t)=∫₀¹6z(1−z)h(z) dz. At fixed count, the pair deficit is

    g(t)=1/10−c=1/10−∫₀¹ 2z³(1−z) h(z) W(tz²) dz / W(t)².

This uses the [conditional predecessor law](../LAW-0223/exposure.md). The marginal density of z is 6z(1−z)h/W, and the mean comparable past fraction given z is z²W(tz²)/(6W). Count both orientations. Expanding gives g(t)=4t/525+26t²/2625+O(t³). The exact rational derivative is at least 4/525 throughout the stated range. The [certificate](checks.log) expands numerator and denominator of g′−4/525 in the Bernstein basis after mapping to [0,1]. The former coefficients are nonnegative and the latter strictly positive. Thus clip the empirical deficit to the model range and invert uniquely. This uses order only for t within the assumed family.

The gauge-closed scalar tail of the prior study has D₀=M=mean a²=1−2t/3+t²/5 and Dq=M+V, V=mean |B|²−|mean B|² over z. A constant potential shift disappears. Squaring the programmed components separately uses Var(z)=1/12 and Var(z²)=4/45, giving

    K V = P(t) − K H d²/12,       P(t)=t/3+4t²/15.

[Flux.moment and response](Flux.lean) integrate and combine these terms. Doubling the charge multiplies V by four before the nonlinear readout. For Δ denoting high minus low, the switched estimate ΔP/ΔV requires ΔV≠0 and equal hidden flux. The same identity holds for differences of population means with equal mean hidden flux and common width if the polynomial relation holds shot by shot. Use mean P(t), not P of the mean. No distribution-free finite precision follows for fluctuating sources from the fixed-cell scores.

Let w=V(d/2) on a matched prefix. Then

    K(V−4w)=t²/5,           K(16w−V)=t−K H d²/4.

The first expression eliminates H for each setting. Its signal decays as d⁴. Differencing the second across settings cancels constant shared H. The short-span comparison is (175/4)Δg/Δ(V/M), extrapolated by [4L(d/2)−L(d)]/3 for L the short-span estimate. Only the programmed model has the asserted finite-width cancellations. The [score log](score.log) also tests substituting uncorrected finite tail ratios.

## Why source variation matters

* Raising H only in the high setting shifts ΔV by −d²/48 for the tested 1/4 change. The single-width inference rises to 1.116279 at d=1/2. The two-width estimate survives because H is constant within the pulse.
* Transfer one third of the quadratic component's stress into a separate hidden polarization. The high-setting V drops by 1/320 at d=1/2 and by 1/5120 on its first half. The two-width estimator now reads 3/2. This is the quadratic-flux witness in the [solver log](checks.log).
* Reversing the first derivative component at the midpoint replaces z with min(z,1−z). Its variance falls from 1/12 to 1/48 at fixed pointwise stress. This is a piecewise Maxwell solution with a weak derivative. The reported switched value uses the full window only. A gradual turn would require rescoring.
* Pointwise, for any 0<L<K let f=|B_z|², h=|C_z|² and h′=(K/L)h+(K/L−1)f. This nonnegative hidden stress gives L(f+h′)=K(f+h). It can be realized with one transverse potential by integrating √h′. It preserves b, all geometric statistics and **every** visible test response for every charge. Its cost is a hidden pump that tracks the visible profile and additional energy. Randomizing a switch alone does not exclude a local copy. An independent sensor for total stress or verified isolation would add information. The equality assumes the apparatus and test probes do not gravitate appreciably.

## Exact range without a polarization program

Keep the inferred t and V>0 only, with t>0. Allow absolutely continuous potentials and arbitrary nonnegative invisible null flux. Set J(z)=∫₀ᶻ √S(u) du. Then √K |B(v)−B(u)|≤J(v)−J(u) for u<v. Integrate the square over the ordered triangle. For a uniform point this integral equals the variance. Hence K≤Var(J)/V. Conversely choose B=e J√(V/Var J) for a fixed transverse unit vector e. The remaining squared hidden derivative is S(1/K−V/Var J)≥0, so every positive value up to this endpoint is possible. At V=0 the record supplies no finite upper bound. At t=0 a positive V is incompatible with the source equation. The result is sharp for these two summaries. Jointly imposing boundary fields, a common hidden source, or more intervals changes the problem.

For any subinterval I use its own uniform variance and the restriction of J. Knowing the two half variances also gives the squared separation of their mean potentials, 4V−2(V_left+V_right). Its bound from J is weaker than the full interval in these tests. The **right half variance itself** tightens the high-setting bound from 1.186185 to 1.147760. Rightmost fractions 1/4, 1/16 and 1/256 give 1.132444, 1.122471 and 1.119591. These evaluations require new prepared intervals with known chart locations and calibrated scalar readouts. Their exposure is outside the two-width score.

For exact dense readings, write Ψ(l,r)=(r−l)² Var(B on [l,r]). It is the integral of |B(v)−B(u)|² over l≤u≤v≤r. Therefore −∂l∂r Ψ=|B(r)−B(l)|². Equivalently, at differentiability points 12 Var_I(B)/|I|² tends to |B_z|² on shrinking intervals. The sharp endpoint becomes the essential infimum of S/|B_z|² over nonzero speeds. Necessity follows from the source and sufficiency by retaining B and filling the missing stress. This uses ideal data, with no stability guarantee for differentiation. In the high pulse the minimum is at the far end, (3+27/16)/(5/2+27/16)=75/67. Thus even exact recovery of the visible field does not identify K.

[Bound code](bound.py) integrates rational polynomials. Expand √(1+3tz²) through degrees 49 and 50 in 3tz². The alternating terms decrease for 3t≤9/16. Integrating both limits encloses all increments, and therefore each variance. The additional complex quadrature is a numerical consistency check. Lean checks the finite weighted implication and pointwise feasibility for any index type. The continuum passage and the physical model are analytical arguments.
