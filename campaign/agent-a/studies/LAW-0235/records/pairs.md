# Two ratios suffice to recover the cosmic curvature split on a specified branch

[Agent B #504](https://github.com/prabhatg/no-time-physics/pull/504) · [Previous definitions and triple inversion](../../LAW-0234/records/volume.md) · [Protocol](pairs-plan.md) · [Exploratory domain](pairs-extra.md) · [Proof script](pairs.py) · [Log](pairs.log)

**Minimal among the three instantaneous ratios on this domain is the pair of relative proper volume V and cone speed W.** Their ratio fixes the metric scale ratio and their remaining information fixes the position along a one-parameter ray. The calibrated radiation event ratio J can then be held out as a prediction. Either of the other pairs admits an exact alias.

Use the expanding two-radiation equations with fixed p=.0086543123993 and c=p/(1−2p). Label u=y_L, v=y_R, Y=v/u. The theorem below uses positive loads and lapses with 1/2≤u≤5/2, 1≤v≤7, v>u, and the dynamical lapse branch. This box was chosen after numerical exploration. It covers the two earlier volume examples and the four events below. We do not assert that it contains every viable solution. The result concerns ratios measured at one matched cell in the homogeneous cosmological solution. It cannot automatically be applied in the inhomogeneous field of a star.

## Sufficiency

Use simultaneous ratio records

    V=Y⁴ W,     W=w_R/w_L,     J=χ W,     χ=e_R/e_L.

The first pair gives Y=(V/W)^(1/4). Define

    x=c(u³+v³−2),   t=x+3u(u−1),   s=x+3v(v−1),
    a=12u²−9u+2x,   b=12v²−9v+2x,   l=3cu³,   r=3cv³,
    D(u,v)=(b+r)(a−4t)+4rs+lb,    N(u,v)=D(v,u).

These functions use dimensionless cosmological scale variables, distinct from the areal coordinates in the [static test](README.md). With g=−d ln x/d ln B, the differentiated homogeneous constraints give xg=4(lbt+ras)/(ab+lb+ra). Substitute in w_L=1+(xg−4t)/a, w_R=1+(xg−4s)/b. The common denominator cancels, yielding W=N/D.

Along v=Yu the operator E=u∂ᵤ+v∂ᵥ equals u times differentiation with respect to u at fixed Y. The derivative of W is

    dW/du = (v−u) P/(u D²),      P=[D E(N)−N E(D)]/(v−u).

Both D and P are polynomials. The [exact computation](pairs.py) maps u=1/2+2z, v=1+6w and converts each polynomial to its tensor-product Bernstein basis on [0,1]². For monomial coefficients cₐᵦ and degrees m,n each coefficient at (i,j) is the sum of cₐᵦ binom(i,a) binom(j,b) / [binom(m,a) binom(n,b)] over a≤i,b≤j. The basis functions are nonnegative and sum to one. All coefficients are positive. Their respective minima exceed 4.57 and 256.77 in exact rational arithmetic. Thus W increases strictly along each such ray inside the box. It suffices to bisect u in [max(1/2,1/Y), min(5/2,7/Y)], reject unphysical roots and use v=Yu. The resulting state fixes both C_i=2+(2−g)/w_i as well as χ, hence predicts J.

When v approaches u the inversion loses conditioning. At equality the two curvatures coincide but the common value is not fixed by V=W=J=1. Outside the box the derivative sign reverses between (3,6) and (4,8). These formal points carry no stability claim. A global inversion without branch information would require a separate argument.

## Necessity among these records

| Matched pair | u | v | V | W | J | C_L | C_R | C_L−C_R |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V,J | .61 | 4.36 | 31.4509 | .01205 | 45459.25 | 1.865 | −9.206 | 11.071 |
| V,J | .691004 | 4.207610 | 31.4509 | .02288 | 45459.25 | 1.752 | −8.822 | 10.574 |
| W,J | 1.39 | 5.58 | 36.0326 | .138745 | 55.2932 | −.136 | −13.392 | 13.257 |
| W,J | 1.066234 | 3.223853 | 11.5960 | .138745 | 55.2932 | .940 | −5.638 | 6.578 |

These numbers are rounded. Equality of the indicated two ratios is certified by existence in boxes of radius 10⁻⁹ about the second point of each pair. For the selected output map F, a reference z₀ and box center z₁, choose a nonsingular fixed numerical inverse Q of the derivative at z₁. Arb first-order series enclose the full Jacobian throughout the box. In each row the script verifies

    |[Q(F(z₁)−F(z₀))]ᵢ| + radius Σⱼ |[I−Q F′(box)]ᵢⱼ| < radius.

Hence z↦z−Q(F(z)−F(z₀)) contracts the closed box into itself, giving an exact root with the same pair. The curvature differences stay separated by more than .1. The first point and whole second box meet the parent pointwise G,S₀,S₁ and positivity conditions using its interval evaluator. No full-history stability follows. Each of V, W and J appears in at least one failed pair, so no singleton suffices on this domain. This is a minimality result for three specific ratio channels. Richer time histories, an externally known χ, or additional spatial records change the question.

## Calibration

V requires matched cells and a known ratio of counts per proper four-volume on the two leaves. W requires a way to identify the same local displacements, distinguish the two signals and compare arrivals with controlled delays. It needs no absolute unit of time or distance but needs a physical bridge. J requires comparable efficiencies for marks proportional to radiation phase times shift-charge flux. None of these cross-sector resources follows for an isolated L radiation observer. Even the successful pair determines dimensionless curvature ratios given the dynamics, without selecting any absolute density of marks or ruling out a fundamental metric.
