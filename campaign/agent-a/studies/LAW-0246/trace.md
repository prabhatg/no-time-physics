# From the Standard Model pressure to a conditional exclusion

[Design](plan.md) · [Direct input](sm.csv) · [Reference curves](curve.csv) · [Numerical propagation](thermal.py) · [Log](thermal.log) · [Running](running.log) · [Adversarial search](attack.py) · [Search log](attack.log) · [Intervals](tube.log) · [Family certificate](robust.log)

## Which plasma is being tested?

**Published theory inputs.** [Saikawa and Shirai](https://arxiv.org/pdf/1803.01038), §§3.3–3.5 and [EOS2018](https://member.ipmu.jp/satoshi.shirai/EOS2018), supply a separate [w table](https://member.ipmu.jp/satoshi.shirai/eos_w.dat) added in 2024. We joined 791 rows to their [energy and entropy table](https://member.ipmu.jp/satoshi.shirai/standardmodel2018.dat) by equal reported temperature, in GeV. See [line numbers](plan.md). The outer rows support interpolation. Errors are theoretical estimates. The authors use QCD running with four-loop beta coefficients, a matching prescription for the top contribution with a temperature-dependent Higgs expectation, and a separate electroweak calculation with perturbative and dimensionally reduced inputs. Threshold matching and pressure normalization correlate temperatures. These are calculated quantities, with neither independent data points nor a supplied joint likelihood.

The crossover side is the [LAW-0243 reconstruction](../LAW-0243/thermal/README.md) of [D’Onofrio and Rummukainen](https://arxiv.org/abs/1508.07161), including the heat-capacity susceptibility, from [901 values](plasma.csv). The join is at 170 GeV. The model uses [Laine and Meyer](https://arxiv.org/pdf/1503.04935) through the high-T calculation in Saikawa–Shirai and through a separate implementation of Eq. 4.6 below. The original EOS15 host was inaccessible in this run. There is no second independent download or error estimate from that table.

| T in GeV | Direct 1−3w | Quoted error ×3 on w | Reconstructed | From Appendix C fits |
|---:|---:|---:|---:|---:|
| 170 | .016303 | .002686 | .017012 | .014474 |
| 500 | .0007272 | .001951 | .0007235 | .003842 |
| 2,000 | .0003423 | .001151 | .0003402 | .0003444 |
| 5,000 | .0003008 | .0008388 | .0002989 | .0000297 |
| 10,000 | .0002792 | .0006705 | .0002773 | .0000916 |

**Numerical.** Direct values here interpolate rounded rows. Differences of fitted g functions can lose the source almost entirely at 5 TeV. At 170 GeV the table has structure at its splice. We use one pressure as the generating function. For x=ln(T/170 GeV), f=Θ/T⁴, p=P/T⁴, e=ρ/T⁴ and u=f/e, impose

    p_x=f,  e=3p+f,  Θ=ρ−3P,  s=T³(e+p),
    D=−d ln a/dx=1+(4f+f_x)/(4e−f)=1/(3 c_s²).

Interpolate u and e separately from the tables and multiply. Crossfade from the tangent at the inherited join with 3t²−2t³, t clipped x/.12. Fit f on x=j/32 through j=131 with cold slope fixed. Integrate from e₀=34.50342350519143, f₀=.5869782958233656, f′₀=.3159615898014326−4f₀. The resulting e may differ from the tabulation. We check it, s and w separately. Changing mesh and blend width gives 564.80–565.08 in the lighter case and 481.10–481.20 at 20 meV. This checks numerical choices only.

## One action and two directions

**Analytic, inherited.** For metric gravity with Lagrangian M²(R+R²/(6m²))/2 and minimally coupled matter, take a flat homogeneous Jordan metric with negligible late vacuum term here. Use M=2.435×10²⁷ eV, Φ=1+Y, Y=R/(3m²), V=dY/d(mt), h=H_J/m, r=ρ/(3M²m²), F=ur. No free coefficient rescales the source without changing the theory.

    (1+Y)h²+hV=r+Y²/4,     dV/d(mt)=F−Y−3hV,
    Y_x=−DV/h,              V_x=D[(Y−F)/h+3V].

Take the expanding root. At a specified section use the [inherited particular solution](inverse.py) (Y₀,V₀) and target scale k. Write A²=[(Y−Y₀)²+(V−V₀)²/Φ]/(√Φ k²). At 170 GeV A measures the incoming free component in target units. At 140 GeV apply the same formula with its local reference and report C=A₁₄₀² as a cold density ratio using conserved entropy and the adiabatic projection to Ω_c h₀²=.1200. This is a diagnostic. Very large C would change subsequent cosmology. A=0 is a boundary condition. The particular solution at finite adiabatic order has a convention dependence.

**Certified, Arb.** [tube.py](tube.py) treats the 132 decimal Hermite values and slopes for each curve in [curve.csv](curve.csv) as exact inputs at j/32. They fix a continuously differentiable source. It checks all 779 interior rows at their actual temperatures. The central and alternative w deviations are respectively below .12 and .27 of each reported error, both g columns within .75 on both curves. At every integration step 0<u<1 and .34<D<2, including between rows. The [parent argument](../LAW-0245/certificate.md) applies piecewise with endpoints at knots. Use 112-bit balls, order 13 and an enclosed order-14 Taylor remainder. For each step a box contains the flow of the central initial point by a strict vector-field displacement check. The error disk evolves by the symmetric Jacobian bound below, with the Taylor ball radii added at the end. For forward evolution the trace of that Jacobian reverses sign.

| m in meV | (Y₀,V₀) at 170 GeV | k | Initial box half width in each coordinate |
|---|---|---:|---:|
| 5.43157422 | (9.34352946794e−7, −3.65332766e−9) | 2.739456e−8 | 8.23e−8 |
| 20 | (6.89038e−8, −7.438e−11) | 7.4397793e−9 | 2.24e−8 |

Forward Y=V=0 at 10 TeV gives 564.91014<A<564.91016 and 481.11172<A<481.11174, with physical dimensionless norms kA≈1.54755×10⁻⁵ and 3.57937×10⁻⁶. Backward on the whole boxes, 10 TeV V lies in [−.07327,−.05137] and [−.008061,−.006288]. X=h²−r−Y, Y and h²−1 are strictly positive. The [previous barrier](../LAW-0245/theorem.md) excludes an earlier rest state for regular expanding continuations with nonnegative matter trace. This statement starts at the specified boxes. No interval theorem here covers the 140–170 GeV transfer, all masses or the mapping from current data into the boxes.

## A bound for an infinite family of equations of state

**New analytic comparison, Lean algebra and Arb enclosure.** Comparing at equal T would require derivative control. Instead compare at equal matter energy density r, retaining x as a label of the reference density. Let U=√r and Z=2(h−U). The reference vector is

    J = D (B, C₁+uU),
    B=Y+[Z(U+Z/4)−Y²/4]/h²,     C₁=2Z−Y/h.

For any regular alternative v(r)=Θ_alt/ρ, use conservation d ln r/d(−ln a)=4−v. Replace D by D(4−u)/(4−v) and u by v. Thus at the same state the vector difference is exactly

    J_alt−J = q D (B, C₁+4U),       q=(v−u)/(4−v).

When |v−u|≤εu, |q|≤εu/[4−(1+ε)u]. No derivative of v occurs. [Source.lean](Source.lean) checks the identity, bound, thermal algebra, Rayleigh inequality and covariance limits. [Z3](check.py) supplies separate exact controls, including a counterexample to leaving an extra uU in the difference.

Set δ=1+Y/h² and b=[Y²/4−Z(U+Z/4)]/h³. Twice the symmetric state Jacobian divided by D has diagonals 3∓δ and off-diagonal b. For the alternative multiply by 1+q. Bound the logarithmic norm above by μ=D(1+|q|)(3+√(δ²+b²))/2. Let S bound the additive difference on the reference solution box. For step length l and entering error R₀ the exiting error before rounding is at most

    (R₀+l S) exp(l μ).

Indeed the norm derivative is bounded by μ times the norm plus S. Evaluate μ on a box enlarged by 2(R₀+l S) and verify exp(l μ)<2, so the first exit cannot occur. This also bounds the line segment in the Jacobian estimate. [robust.py](robust.py) encloses both complete boxes.

| m in meV | End density at reference T | Lower X | Lower Y | Lower h² |
|---|---:|---:|---:|---:|
| 5.43157422 | 3 TeV | .000298 | .0000495 | 5.326 |
| 20 | 5.5 TeV | .0000711 | .0000118 | 4.440 |

**Certified conditional result.** The bounds hold throughout the class with ε=.015 from the common cold density to the listed density. Above it only the barrier hypotheses are needed. The earlier exclusion applies to starts at or above that density. An alternative's temperature there may differ. A 2% pilot for the lighter mass lost the sign of Y with this enclosure. That failure supplies no 2% counterexample. The 1.5% condition is sufficient and has no measured confidence level.

## An explicit rival and the role of the microscopic calculation

**Exploratory numerical fit, followed by independent interval evaluation.** Vary f by the local tabulated 3δw times e times a cubic B-spline expansion with 24 uniform breakpoints on [.25,4.2] in x and a smooth turn-on. Minimize the largest coefficient by successive linearizations, imposing a sampled trace floor and two backward endpoint equations. The [fitted coefficients](attack.log) reach .264021. Exact decimal propagation of the resulting curve from rest gives A<10⁻⁴ (about 5.07×10⁻⁸ in the rounded convention). The numerical full-precision crossover then gives C≈1. Multiplying the fitted change by .999 or 1.001 gives C=2.441 or .2045. These are conditional sensitivities, with no prior on the coefficients. Optimizing on the endpoint forfeits predictive status. Matching pointwise errors does not establish compatibility with the same renormalization scales, perturbative coefficients or correlators at every temperature.

**Numerical microphysics controls.** [running.py](running.py) evaluates the separate terms of [Laine–Meyer Eq. 4.6](https://arxiv.org/pdf/1503.04935#page=6) with three generations, rounded weak-scale inputs inspired by [Buttazzo et al.](https://arxiv.org/abs/1307.3536), one-loop running from 173 GeV to πT, fixed ν²=(125 GeV)²/2, and only the top Yukawa. At 2 TeV the leading strong term in f is +.04662. The electroweak gauge, Yukawa and Higgs quartic pieces are +.001200, +.003114 and −.000101. The combined order-five screening correction is −.07122. The strong cancellation makes this truncation alone unreliable for the sign. Retain the published combined history as central. As sensitivity tests subtract a single leading contribution above the join or add the change in this truncated piece when varying μ by two. Dropping the gauge or top terms gives A=503 or 415. Scale shifts give 353–733. These are neither a factorized extraction of the full trace nor covariance estimates.

For a wrong-threshold control add fixed vacuum-mass top and Higgs gases with f=g z³∑(±1)^(j+1) K₁(jz)/(2π²j), z=m_i/T, g=12 and 1. Their contributions at 2 TeV sum to .00402, yielding A≈611 after the blended change over the full history. Above symmetry restoration this double counts degrees of freedom and misses the temperature-dependent masses. The comparison shows why a free pole-gas substitution is dangerous. The primary table already incorporates thermal electroweak effects.
