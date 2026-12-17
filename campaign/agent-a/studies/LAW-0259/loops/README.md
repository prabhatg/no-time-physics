# How fragile is the sign prediction?

[Protocol](plan.md) · [Thermal extension after #555](thermal.md) · [Lean](Loop.lean) · [Checks](stress.py) · [Log](stress.log)

Independent challenge within Agent A, using LAW-0258's potential and printed trace inputs. Interpret all couplings as matched at a common reference, with subtracted vacuum energy, aligned QCD angles and fixed linear conformal charge. Retain the leading trace insertion. No observational likelihood.

## The cold zero survives radial relaxation at tree level

Let Z=R exp(iϕ), R=r/v, x=cos ϕ, and K=1−Re(Z⁷+Z⁸)/2. On the valley ℓRx+qR²+bR⁴=1 with ℓ+q+b=1, 0≤ℓ≤1/4096, q≥0 and b≥1/2. These loose conditions include the proposed ℓ≈1.88×10⁻⁴⁰. Lean proves R≥1, R−1≤(1−x)/4096 and R≤2. For n=7,8 each Rⁿ−1≤(2ⁿ−1)(R−1). The circle chord bound K(1,ϕ)≥(1−x)/4 beats the radial correction ≤191(R−1). Loop.unique proves K≤0 forces x=R=1 given the two unit phase pairs and their dot product x. Conversely K=0 there. The two nonnegative cold QCD terms vanish together only when θ and dK are multiples of 2π. Since |dK|≤.005(1+192)<2π, only alignment survives. The trigonometric identification, periodicity and physical coefficient choices are external to Lean.

## Thermal determinant

Write a=χ/[1+(T/.155)⁸], Y=ετ with τ=ρ−3P, η=θ+s d K, and U=a(1−cos η)+χ(1−cos θ)+Y sin θ. Evaluate derivatives at R=1 and fixed θ **before** substituting the minimizing θ. Denote the minimized amplitude by B=|χ+iY+a exp(i s d K)|. Using the [one-loop Bose free energy](https://arxiv.org/pdf/1707.03001), the term linear in the small phase-dependent Hessian is

    δW = T²/24 [(U_ϕϕ + α(U_RR−9U_R))/v² + B/f²],
    α = 6/π² ∫₀^∞ du u² / [E(exp E−1)],   E²=u²+(mI/T)².

Here mI=10.78 GeV. This uses canonical scalars in a local homogeneous free energy with the QCD bath already integrated out. The radial mass shifts because the tree saddle moves by −U_R/(v²mI²). For (1−R⁴)² the third-to-second derivative ratio is 9. The transverse Cartesian connection term cancels at the displaced stationary radius. The two light modes contribute their Hessian trace at this order even with mixing. This is the real hard-mode term only. A negative infrared mass needs dynamics, and the assumption of a momentum-independent QCD vertex up to thermal momenta needs matching.

For i=ϕ,R use U_ii=a[d²K_i² cos η+s d K_ii sin η]. At ϕ=0 use sin η=−Y/B, cos η=(a+χ)/B and η″=s d·56.5[1−a(a+χ)/B²] along θ equilibrium. The script uses those derivatives and B″=s aYd·56.5/B. Since the massive integrand decreases with mass, 0≤α≤1. Arb bounds |δW″|/|W″| below **4.70×10⁻⁹** for either sign over 4–8 GeV, conditioned on .001≤Y/χ≤.02 and 0<a/χ≤10⁻¹¹, allowing each population independently from empty to Bose at this order. This bound omits hard matching, counterterms, thermal shifts of the trace model and higher loops.

At 6 GeV the fourteen positive-sign optima have η=0 and common B. Their first-order splittings are proportional to K_ϕ²+αK_R². Numerical integration gives α=.212337. The seven reflected pairs span 4.42×10⁻³⁴ to 9.65×10⁻³³ GeV⁴ after dropping the common term, cheapest at ±2.71950 radians. The equal energies split even though the local sign survives. With no scalar populations this correction vanishes. No claim of tracking or physical resolution follows.

## Holomorphy does not protect the free energy

At fixed Cartesian background the isotropic contraction with dimensionless variance w per component annihilates K. Applied to U it gives a w d² cos η |∇K|²/2 with |∇K|²=113/4+28 cos ϕ on the circle. Thus at zero trace the leading reduced potential near alignment in units χd² is 56.5²ϕ⁴/16−7wϕ² up to a constant. Even this small perturbation splits the quartic minimum, with |ϕ|≈√(56w)/56.5. The .05 GeV shell w=(.05/4πv)² gives 4.46×10⁻¹⁰ radians. The formal 1500 GeV shell gives 1.34×10⁻⁵ radians. These are tests of a local contraction prescription.

For a radial-only contraction use w U_RR/2 with w=−(mI/4πv)² from differentiating the real scalar vacuum determinant at μ=mI, holding the reference radius fixed by a tadpole subtraction. The cold curvature coefficient in units χd²w/2 is −7796.75 instead of −28. None of the three hot corrections exceeds 3×10⁻⁹ of the 6 GeV signal because each carries a(T). The formal radial cold correction is 185 times that signal. Inserting a cold susceptibility as a local vertex at heavy momentum is uncontrolled. This exercise gives no scheme-independent lower bound.

## A matched universal rival

Use the [tensor multi-scalar metric framework](https://doi.org/10.1088/0264-9381/9/9/015). Add C J to the potential and (c+e sin θ)J to ln A, with J=|Z|⁶|Z−1|²/2. J and its gradient vanish at alignment. Its expansion starts at degree six at the origin. The leading θ pole, spin, linear material charges and cold alignment survive for C≥0. Free finite parts cost up to three parameters. For C=e=0 even the leading cold vacuum potential is unchanged. This metric variation does not preserve all nonlinear matter responses.

On the circle J=1−cos ϕ. Write X=Y/χ, Z₂=X²χ/B₀, Q=.2825 Xa/B₀, B₀=B(0). Then

    v² mϕ² / χ = C/χ + (c/ε)X − (e/ε)Z₂ − s Q.

For positive Q a common shift inside (−Q,Q) preserves opposite signs. Above Q both are stable, below −Q both unstable, at equality one is marginal. Z3 checks these cases. At 6 GeV the threshold is C=9.058×10⁻²¹ GeV⁴ or c=1.420×10⁻²³ individually. For e=C=0, **c=.2825 ε/2=3.580×10⁻¹¹ removes all extra global minima** for Y>0 and a≤χ. Indeed K≤56.5 J by the chord triangle inequality and B²−B₀²≤2aYdK≤2B₀ cτJ. Loop.global gives B−B₀<cτJ off alignment. Local trapping elsewhere remains possible.

Measure the signed curvature at .155, 1 and 6 GeV. Subtract the extrapolated straight line through the first two points in X. This kills C and c. For e=0 a sufficient per-row absolute error in v²mϕ² is below 1.44×10⁻¹⁴ GeV⁴ by dividing the absolute signal by the sum of absolute weights. With e free, the positive sign reproduces the negative baseline on those three rows at C≈5.822×10⁻¹⁴ GeV⁴, c≈−3.795×10⁻¹⁴, e≈−7.609×10⁻¹². This changes the cold inflaton phase mass to 2.044×10⁻¹³ GeV. A fourth row at 2 GeV misses by 5.910×10⁻¹³ GeV⁴. Project out Z₂ too using the ratio of its two extrapolation residuals. A sufficient error is now below 1.32×10⁻¹⁴ GeV⁴. Arb verifies the margins with exact recalibration for each trace in the quoted rounding boxes. The weights must use the true inputs. Unknown plasma systematics, extra operators and no demonstrated curvature instrument prevent an empirical claim. These are static, metric-calibrated targets.
