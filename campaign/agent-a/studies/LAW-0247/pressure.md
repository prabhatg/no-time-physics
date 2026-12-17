# Does one running pressure admit the cancellation?

**Conditional answer.** All six fitted shapes fail a two-temperature test of the correlated pressure family. For five scale choices, *every* value of its strong coefficient fails to prepare the cold abundance from the zero state. This family models particular perturbative uncertainties. The conclusion does not cover the full microscopic Standard Model.

[Design](plan.md) · [Numerical model](pressure.py) · [Grid](pressure.log) · [RG intervals](contrast.py) · [Cold bridge](bound.py) · [Coefficient cover](cover.py) · [Lean algebra](Bridge.lean) · [Z3](logic.log) · [Shape counterexamples](shape/README.md)

## What was varied

**Published inputs.** [Saikawa and Shirai, Eqs. 3.39–46 and discussion of Eq. 3.79](https://arxiv.org/pdf/1803.01038) and their [EOS2018 tables](https://member.ipmu.jp/satoshi.shirai/EOS2018) give a direct trace fraction from w, pressure information and theoretical errors. The [matched 791 rows](sm.csv) and [crossover table](plasma.csv) are inherited with [column provenance](../LAW-0246/trace.md). The low end uses [D’Onofrio and Rummukainen](https://arxiv.org/abs/1508.07161) through their heat capacity and the common pressure reconstruction. The original EOS15 download remained unavailable. We use the published [Laine–Meyer Eq. 4.6](https://arxiv.org/pdf/1503.04935) and the combined thermal table. Three-flavour [continuum QCD](https://arxiv.org/abs/2501.11603) cannot calibrate the six-flavour coefficient by itself.

Let x=ln(T/170 GeV), p=P/T⁴, f=Θ/T⁴=p′, e=ρ/T⁴=3p+f, u=f/e=1−3P/ρ and D=1+(4f+f′)/(4e−f)=−d ln a/dx. Set s=log₂[μ/(πT)], q=q_c/5000, each in [−1,1]. These are two shared nuisances, not independent draws at each temperature. Use six active flavours over the hot range and define

    a_s = α_s/π = g₃²/(4π²),  L=ln[μ/(2πT)],
    P₆/T⁴=(8π²/45) Σⱼ pⱼ(a_s,L,q) a_s^(j/2),  j=0,2,3,4,5,6,
    F₆ = β(a_s) ∂(P₆/T⁴)/∂a_s at fixed μ/T,
    β(a_s)=−8 Σⱼ βⱼ (a_s/4)^(j+2),  j=0..3.

Use [four-loop coefficients Eq. 11](https://arxiv.org/pdf/hep-ph/9701390) and rounded [weak-scale inputs](https://arxiv.org/pdf/1307.3536) at 173 GeV. The pressure constant enters only p₆. The electroweak part E includes hypercharge, weak, Yukawa, Higgs quartic, mass and electroweak screening terms of Eq. 4.6. Omit its pure strong terms already represented in F₆. Use one-loop running for the weak, Higgs and top variables, including one-loop strong running *inside their evolution*. Use the four-loop strong coupling in the explicit mixed term. Keep ν²=(125 GeV)²/2. No independent pole-mass gas is added above symmetry restoration.

**Model assumption.** Set f=f_ref+B(x)[F₆(s,q)+E(s)−F₆(0,0)−E(0)] with B=3t²−2t³, t clipped x/.12. Integrate p from the same 170 GeV value. Preserve the [previous reference](thermal.py), its top threshold, condensate and splice. Vary only the stated contributions. At 2 TeV F₆+E≈.004346 at nominal inputs versus f_ref≈.011734. The residual matters. Its temperature dependence, chemical equilibrium, missing orders and the crossover normalization are not bounded by this calculation. This is a matched variation, not a first-principles computation of the entire pressure. No unique probability distribution is assigned to scale variation.

## Response before fitting

**Numerical.** [Adjoint](adjoint.py) and [output](adjoint.log) evolve signed free coordinates at 170 GeV in units of k. For X′=G(x,X,θ) integrated hot to cold, propagate W′=−W G_X from W(0)=I back to the hot boundary. The derivative is −∫₀ˣʰ W G_θ dx/k with vanishing initial perturbation at the hot end. Columns vary all 131 nonfixed Hermite-grid values through the spline, its derivative and its primitive. Three Gaussian directions at each mass match independent finite differences at the stated tolerance. At the lighter mass the old rival moves (−559.70,−76.53) to (−.575,1.267) at linear order. Nonlinear tuning is needed to cancel the remainder. Bins above 1.4 TeV contribute with one sign to the first coordinate, while colder bins show oscillatory cancellations.

**Grid and covariance.** For each mass the 17×81 grid has 793 pairs within the marginal w, gρ and gₛ errors at all 779 in-range rows and passing the sound-speed check there. Of these 357 retain positive trace at the sampled rows. At 5.43157422 and 20 meV respectively the smallest sampled incoming amplitudes are 37.01 and 29.66. Requiring positive trace raises them to 108.26 and 112.65. No point on this grid achieves cancellation. This statement alone excludes no continuum.

At the center the derivative of (ln A, ln C) with respect to (s,q) is approximately

    J₅ = [[−.383775, −2.272638], [−.766977, −4.541049]]
    J₂₀= [[−.357706, −2.140926], [−.715394, −4.281801]].

For an assumed covariance Σ=σ²[[1,r],[r,1]], Cov(ln A,ln C)≈JΣJᵀ. The corresponding covariance of the fraction u is ∇u(x)Σ∇u(x′)ᵀ with ∂u=(e∂f−f∂e)/e² and ∂e=3∫∂f dx+∂f. At r=0 the lighter log-density variance is 21.209σ². It ranges from 14.940 to 27.479 times σ² at r=−.9 and .9. Centered half-steps .0002 and .0001 agree. These are local synthetic sensitivities. The tabulated errors do not specify this covariance.

## A continuous test using two temperatures

**Exploratory choice followed by an Arb certificate.** The q slopes of f at 700 and 2000 GeV have ratio near 1.46. We chose the following contrast after examining the shapes

    W = f(700 GeV) − 1.46 f(2000 GeV).

For the continuously evaluated running correction on top of the reference cubic, −.00109<W<.00234 for **every** s,q in the square. For the six fixed cancellation histories W ranges from .021466 to .058054. See [enclosures](contrast.log). The wider proof cuts |W|<.004 and W>.021 give a separation greater than .0069 in at least one of the two f values. The exact inequalities are [checked in Lean](Bridge.log). The reference and shape cubics use their stated decimal coefficients. The RG correction here is evaluated directly at T, without interpolating it from a mesh.

[contrast.py](contrast.py) independently differentiates the logarithmic pressure expansion analytically. It uses 112-bit balls and integrates the running with a degree-five Taylor polynomial. On every step of length l, the box enlarged by l/2 satisfies |βᵢ|<1/2 componentwise. The enclosed sixth coefficient over that box bounds the remainder. The vector field on the box times [0,l] encloses the intermediate states. The two temperatures share 2048 aligned scale cells. The difference is affine in q, so both endpoints suffice. In contrast the numerical evaluator uses complex-step differentiation. The two selected temperatures would be a useful correlated measurement. Passing this test is necessary for this family, never sufficient for the dynamics. Other tuned curves could pass it.

## From cold density to a barrier

**Assumed theory and projection.** Keep minimal Jordan coupling, M²(R+R²/(6m²))/2 and flat expanding FLRW. Put Y=R/(3m²), V=dY/d(mt), h=H/m, r=ρ/(3M²m²), and U=√r. Use the positive root (1+Y)h²+hV=r+Y²/4. For Z=2(h−U) one obtains

    Y′=D [Y+(Z(U+Z/4)−Y²/4)/h²],
    Z′=D [2Z−Y/h+uU].

[build.py](build.py) samples the inherited susceptibility reconstruction at 401 uniformly spaced log temperatures from 140 to 170 GeV. [cold.csv](cold.csv) fixes exact decimal f and f′. Integrate the piecewise cubic Hermite trace from the common 170 GeV pressure, including in the cold direction. For [hot.csv](hot.csv) use knots j/32, five scales s=−1,−.5,0,.5,1 and q=0,1, then extend affinely in q. The certificates refer to the frozen decimals, not the rounding accuracy of their derivation. The two-point RG test and the dynamical spline test are distinct.

At 140 GeV project C=[(Y−Y₀)²+(V−V₀)²/Φ]/(√Φ k²), Φ=1+Y>0, using the rounded section centers and scales in [bound.py](bound.py). They follow the [inherited finite-order subtraction](inverse.py) and target Ω_c h₀²=.1200. For any C≤1.1, [Lean](Bridge.lean) and [Z3](logic.py) verify that the two coordinates lie within 1.05k of the center, including the possibility of an initially unknown Φ. The algebra uses t=√Φ and first bounds t<1.000004. This covers all projected phases. Late entropy, nonlinear production or a different definition of the projection could change the physical target.

**Certified, Arb.** [Backward transport](bound.log) starts with that box, including all C from zero through 1.1. At 170 GeV it implies A<3.161 for the lighter mass and A<2.351 for 20 meV. Continuing the same disks to 10 TeV with s=q=0 gives

| m in meV | lower Y | upper V | lower h² | lower X=h²−r−Y |
|---:|---:|---:|---:|---:|
| 5.43157422 | .001684 | −.05817 | 658.51 | .3818 |
| 20 | .000612 | −.00683 | 48.55 | .01718 |

Both reach the [previous invariant region](../LAW-0245/theorem.md), excluding any earlier rest on a regular expanding continuation with nonnegative matter trace. This closes the assumed 170 GeV box gap for these two specified projections.

**Certified continuous coefficient.** At the lighter mass start Y=V=0 at 10 TeV, sweep all q∈[−1,1] at each of the five frozen scales. [cover.py](cover.py) bisects closed dyadic q intervals and checks that their union covers the whole range. The [484 accepted cells](cover.log) all imply A>5 at 170 GeV, disjoint from A<3.161. Even sign-changing hot traces are admitted when regular. No extra assumption of positive trace is needed for this zero-state test. Floating output is rounded only after an interval lower endpoint is computed. The code requires a .001 safety margin before accepting a bound greater than five. An arbitrary nonzero initial displacement, a continuum of intermediate scales, and all other masses are outside this certificate.

**Interval method.** Follow [the logarithmic norm construction](../LAW-0246/trace.md). Solve the central initial point with enclosed Taylor coefficients through order k−1 and kth remainder on a verified enclosing box, stopping at every knot. The coefficients include interval q for an entire cell. Transport the entering error for each fixed q on the same flow by the largest symmetric Jacobian eigenvalue bound. For reverse time this is D(3+√(δ²+b²))/2 with δ=1+Y/h² and b=[Y²/4−Z(U+Z/4)]/h³. The forward bound subtracts 3D. Evaluate on the midpoint box enlarged by twice the entering error, check growth below two and add the Taylor endpoint radii. Thus uncertainty in q enters the local interval flow and is not silently held at a midpoint. The argument uses ordinary real ODE estimates outside Lean.

## What the fitted shapes establish

The independent [monotonicity attack](shape/README.md) includes a positive, increasing absolute trace with decreasing f and u and subradiation sound speed. All five fitted examples satisfy the table checks, reach A<5×10⁻⁷ and pass [the 140 GeV projection](shape/bridge.log) to 3 parts per million. They fail W. Consequently monotonicity and marginal errors are insufficient to infer the preparation. There is no calibrated probability for these adversarial histories.
