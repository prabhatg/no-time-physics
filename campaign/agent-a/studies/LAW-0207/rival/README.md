# Which neutral-source readings fix a decay width?

**Certified within the spectral action.** A calibrated off-shell probe bounds the unknown inverse residue. Two give a sharp interval. Four determine the added inverse derivative to within 0.005% for ideal readings. Yet two positive short-distance completions match both real mass calibrations and all four spacelike readings and fall on opposite sides of the 1% complex width gate. Their separation is deliberately tiny. It matters to mathematical identifiability, well below the credibility of the field-theory truncation.

[Initial forecast](plan.md) · [Exact checks](guard.py) · [Lean](Residue.lean) · [Leading results](proof.log) · [Recovery](reconstruct.log) · [Complex poles](contour.log)

## Model and what is actually measured

Use the supplied metric, mass unit, ℏ=c=1, unit Dirac particle, μ and 1 vector masses, and common charge of LAW-0206. Let n=m² be either 2.25 or 3.9601. Each rest channel has its own real cost and on-shell triangle calibration. The same high-mass modification is used at both depths. Write F=c−Π. Retune the cost to preserve Re F(n)=0. In addition to the common reference inverse permit

    ΔF(s)=(n−s)[κ+∫ dν(t)/((t−s)(t−n))],   κ≥0, dν≥0, t≥20.

A positive atom w contributes −w/(t−s) plus its subtraction. It is realized by a canonical extra neutral pseudoscalar with mixing √w. Its component in the Euclidean kinetic matrix is positive, and the subtracted Schur complement increases at spacelike momentum. No new cut opens at the rest energies. κ is a bare kinetic term. The strongest rival below sets κ=0. These modes are additional assumptions, with no independent charged coupling, gravitational vacuum subtraction or high-energy fit. The old charged-vector D(0) remains fixed.

Assume a calibrated source of known normalization. Measure the neutral inverse, subtract the known reference including any two-vector part, and define X_q=ΔF(−q)/(n+q). This requires absolute amplitudes in a fixed source and contact convention. The comparison is between two theories at the same nonzero X values. If even one such excess vanishes exactly, positivity fixes the extra response to zero. A changed normalization, a free local production amplitude or an indistinguishable external-source contact defeats that inference.

## Leading width

**Analytical reduction with certified coefficients.** Set L=−ΔF′(n)=κ+∫dν/(t−n)². With no independent absorptive amplitude the leading width is the numerator of the [old triangle formula](../../LAW-0206/width.md) divided by d₀+L, where

    d₀=∫₄²⁰ t√(1−4/t) dt/[8π²(t−n)²].

[Arb evaluator](proof.py) uses y=√(1−4/t) for d₀ and one analytical quadratic integral over the triangle at fixed sum of parameters. The exchanged-mass and zero-mass controls pass. Zero phase space counts as zero width. These numbers precede iteration of the complex pole.

| m | μ | Baseline Γ/(2−m) | Additional L needed for 1% |
|---|---|---|---|
| 1.50 | .50 | .000152847 | Already passes |
| 1.50 | .25 | .000292514 | Already passes |
| 1.99 | .50 | .011628079 | .033324138 |
| 1.99 | .25 | .014703927 | .096281765 |

At m=1.99, d₀=.20468381017. With unbounded positive additions the infimum of this leading width is zero. This changes the hypotheses of the historical lower bound.

## Sharp off-shell inequalities

**Proved finite implications and certified real inequalities.** Let dλ=dν/(t−n)² with κ an atom at infinity. Then X_q=∫(t−n)/(t+q)dλ and L=∫dλ. It follows that

    X₀ ≤ L ≤ [20/(20−n)] X₀.

Both endpoints are attained by the two extremal locations if κ is allowed. With no kinetic term the infinite endpoint is a limit. At the shallow depth an excess ΔF(0) below .1058368076 for μ=.5 or .3057889979 for μ=.25 guarantees the leading failure persists. These tolerances assume exact calibration of the other inputs.

For X₀>0 tilt λ to probability by the factor (t−n)/(t X₀). Write r=t/(t+4), a=5/6, p=X₄/X₀=E r and h(r)=4r/[(n+4)r−n]. Since a≤r≤1 and h is convex,

    h(p) ≤ L/X₀ ≤ [(1−p)h(a)+(p−a)]/(1−a).

A single atom at r=p and the mixture of endpoints with the same p attain the bounds. Tangent and chord remainders are checked exactly. The worst relative span, upper divided by lower minus one, is n(n+4)(1−√a)²/[4((n+4)a−n)] at p=√a. It is 2.238% at the shallow mass. At p=11/12 and X₀≈.02999001 the μ=.5 leading width ranges from .00998456 to .01001549 of the gap. This is a constructed calibration.

**More restrictive counterexample.** Even requiring the same UV change at both depths leaves ambiguity. Take the rational function with zeros s=0,−4,2.25,3.9601 and denominator (20−s)(32−s)(64−s), monic numerator. Its polynomial part has slope −1. Assign that term and the negative residues in the basis 1/(t−s) to model A, and subtract model B containing minus the positive residues. Subtract each at n. Then A and B have the same inverse readings at both calibration points for either n. [Exact witnesses](proof.log) give opposite leading decisions with a shared positive scale chosen to straddle the tolerance. At μ=.5 their inverse readings differ at s=−1 by about 8.55×10⁻⁶.

## Four readings and no added kinetic term

**Exploratory [reconstruction](extension.md).** For q=0,1/4,1,4 put y=1/t, P(y)=∏(1+qy), T(y)=8(40y−1)⁴−8(40y−1)²+1 and ε=P(1/n)/T(1/n). The numerator P−εT vanishes at 1/n. Expand its quotient by 1−ny in the four polynomials P/(1+qy). The resulting exact coefficients c_q give

    |L−Σ c_q X_q| ≤ ε L,

since |T|≤1 on [0,1/20] and P≥1. The bound is .00004937 at m=1.99. The cancellation is substantial. Independent absolute errors ≤δ on each excess inverse value add at most 168.307δ at this depth. At μ=.5 near the leading decision, δ=10⁻⁶ allows an absolute derivative error of about .000170. [Exact coefficients](reconstruct.py) and logs retain the deep control.

The second rational counterexample adds zeros −1/4,−1 and uses six pole locations 20,24,32,48,96,384. Split the partial fractions as before. The polynomial part is constant, so κ=0. Each rival uses three poles. Four spacelike inverse readings and both real mass calibrations agree exactly. All these equalities survive multiplication by any common positive strength.

**Stress constraint.** For the minimal scalar projected vertex at unequal s and t, the coefficient of the symmetric momentum tensor is [F(s)−F(t)]/(s−t), with trace coefficient [sF(t)−tF(s)]/(s−t) in the convention of [guard.py](guard.py). The contraction gives F(s) times the second momentum minus F(t) times the first. Thus the matched readings also match these unequal-leg insertions. A coincident-leg derivative or independent timelike reading adds information. The normalized soft Ward charge cancels the residue. A separately allowed transverse term built from the square of q²(p+r)−(s−t)q, q=p−r, preserves conservation and can change a finite metric vertex. Conservation alone does not remove this freedom.

## Does iteration erase the reversal?

**Exploratory [complex test](complex.md), certified in the reference EFT.** I read the parent pole evaluator after the leading tests. I kept its local matching and branch prescription but evaluated the shallow cuts with a new deformed-contour calculation. For each lower and pseudo-threshold a,b, use t=a+(20−a)x²[1−i(1−x²)] on 0≤x≤1 for open channels, omitting the imaginary part on closed channels. The contour runs below the pole to continue the upper-rim value. Use √[(t−a)/(t−b)] with the positive endpoint convention. The densities multiply this factor by t/(8π²) for fermions and by the matched coefficient times (t−a)(t−b)²/t for vectors.

[Verifier](contour.py) integrates fourteen Taylor coefficients of Π around n and subtracts the real constant. On the open contour |t−n|>.039 since whenever the real part is within .25 the imaginary magnitude exceeds 1. On the real closed contour the closest threshold is 4. Throughout, |t|, |t−a| and |t−b| are below 30, |t|≥.25, the square-root magnitude is ≤1 and |dt/dx|<60. The integrated absolute zeroth kernel is below 10¹⁰ across all channels. For radius R=.0004, θ=R/.039, bound the Taylor remainder by E=10¹⁰θ¹⁴/(1−θ) and its derivative by E[14+θ/(1−θ)]/R. The added rational terms are evaluated directly. A fixed-slope iteration at each proposed complex root maps a disk of radius 10⁻¹⁵ strictly into itself with contraction below .01. This certifies one local root. The displayed intervals are rounded outwards by Arb.

**Failed transfer retained.** The leading straddling scales give two passes in the complex calculation. Choosing new common scales for this diagnostic alone restores opposite decisions.

| μ | Baseline complex Γ/gap | New common scale | A | B |
|---|---|---|---|---|
| .50 | .01162571244 | .532313340 | .01000000091 | .009999999094 |
| .25 | .01470120395 | 1.539304494 | .01000000208 | .009999997928 |

These scales are tuned after scoring. Missing higher orders can dominate all differences. The pole check is for the shallow channel only. Both real calibrations and the deep leading-width controls are retained.

Run `bash replay.sh` with the parent dependencies. The integer-scaled lemmas cover the affine inequality, straddling, positivity implication and Ward subtraction. The continuum measures, contour deformation, physical coupling and extension beyond the given effective action are not Lean theorems.
