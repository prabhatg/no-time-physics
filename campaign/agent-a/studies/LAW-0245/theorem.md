# A past obstruction to a scalar at rest

[Action](../LAW-0239/action.md) · [Lean](Barrier.lean) · [Z3](checks.py) · [Interval certificate](certificate.md) · [Counterexamples](escape.md)

**Conditional result.** In an expanding flat homogeneous solution of metric quadratic gravity, a simple region of state space cannot be reached from an earlier stationary scalar with nonnegative matter trace. This conclusion takes no high-temperature pressure function as input once the state has entered the region. Determining whether the state lies there requires a dynamical calculation. We do that separately below 10 TeV.

## Equations

Take the Jordan action M²(R+R²/(6m²))/2 with minimally coupled matter, signature (−+++), and ℏ=c=1. Include any constant vacuum contribution on the matter side. The phase convention is angular frequency. Write C=3M²m², r=ρ/C, F=(ρ−3P)/C, Y=R/(3m²)=Φ−1, h=H_J/m, V=dY/d(mt_J), H=h². The sign of F is minus the mixed stress trace. With this choice the [trace and constraint](../LAW-0244/history.md) give

    (1+Y)H+hV=r+Y²/4,    dV/d(mt_J)=F−Y−3hV,
    dh/d(mt_J)=Y/2−2H.

Mass m, reduced Planck scale M, homogeneous metric dynamics and the matter law are inputs. No Jordan time coordinate is read by the detector. An observer in the ranging study gets only oscillator readings, returns and sampled counts.

Run toward the past in ℓ=ln(a_R/a), with ℓ=0 at the hot boundary. Write a dot for d/dℓ, not a clock derivative. For h>0 define X=H−r−Y. Total stress conservation and the constraint imply

    Ḣ=4H−Y,    ṙ=4r−F,
    Ẏ=−V/h=Y+(X+Y−Y²/4)/H,
    Ẋ=4X+3Y+F−Ẏ.

## Barrier

Suppose X>0, Y>0, H>1 at entry, and r≥0 and F≥0 on an earlier interval. Then H>Y and

    3Y/4 < Ẏ < X+2Y,     Ẋ > 3X+Y,      Ḣ > 3H.

The first lower bound uses Y²/H<Y. For the upper bound drop the negative term and use H>1. Thus all three defining quantities increase while in the region. If an exit existed, at its first point they would all still be at least their initial values by monotonicity, a contradiction. In particular **V<0 at every earlier point on the regular expanding branch**. Displacement is unrestricted at the proposed earlier rest point. The result also precludes a bounded Y extension through infinitely many earlier e-folds since Y>Y_R exp(3ℓ/4) for ℓ>0. This rules out that boundary condition within the assumed equations. It does not justify extrapolating an effective action to arbitrary curvature.

Lean checks the algebra, the continuous first-exit argument on a compact interval and the velocity sign as separate implications. The persistence lemma uses globally continuous functions and the derivative condition on the open interval. Extend a continuous finite segment by constants outside it. For finitely many pressure jumps apply the argument on each piece, with continuous total density and no surface impulse. A different constraint, extra curvature operators, a bounce, or a change of gravitational branch requires new analysis.

## How much negative trace would be needed?

The following extension uses an independent reviewer's stronger variable. Until the first earlier rest, let q=Y/H and D=−hV−Y. Start at the certified boundary where D>0. If r≥0, at q=1 the identity

    q̇=1/H−r/H²−3q+3q²/4

gives a strictly inward derivative when H>1. While q<1, H grows faster than exp(3ℓ). Y stays positive because V<0 up to rest. At rest D=−Y<0, so D must cross zero first. Differentiating gives

    Ḋ=(5−q/2−1/H)D+(4−q/2−1/H)Y+F > (7/2)D+F

until that crossing. Multiply by exp(−7ℓ/2) and integrate. At a putative rest after L backward e-folds, a necessary condition is

    ∫₀ᴸ exp(−7ℓ/2) max(−F,0) dℓ > D_R.

This also covers nonconstant equations of state. For P=ρ the integral is 4r_R[exp(5L/2)−1]/5. If |P|≤ρ, r≤r_R exp(6ℓ) and the stiff case is an upper envelope for the available negative trace. Thus the same lower bound on L applies even with intervening positive trace. The [independent calculation](independent.log) uses outward rounded central-profile entry bounds. The widths refer to e-folds of expansion, not seconds.

| m, meV | D_R lower bound | Necessary L greater than | Constructed L at P=ρ |
|---|---:|---:|---:|
| 5.43157422 | 1.39459 | .001055 | .00127842 |
| 20 | .041677 | .000425 | .00050071 |

For example the light bound uses h>25.68, −V>.0544, Y<.0024 and r<660. The heavy one uses 6.97, .00609, .00077 and 49 respectively. These rounded bounds are from the baseline boxes alone. The [escape experiment](escape.md) verifies explicit trajectories. Lean checks the rearrangement, derivative bound and inward sign. The integrations are analytical.
