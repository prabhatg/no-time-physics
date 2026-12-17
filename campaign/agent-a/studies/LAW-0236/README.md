# LAW-0236 · Can the extra gravitational force be hidden without destabilizing matter?

[Central action](action.md) · [Two-parameter test](family.md) · [Compressible body](star.md) · [Growth certificate](tide/README.md) · [Cosmology](cosmos/README.md) · [Visible records](bridge/README.md) · [Eleven sectors](joint.md) · [Verification](audit.md) · [Next](next.md)

**The quartic interaction fixes the radial force profile but fails three independent stability tests.** It gives a negative kinetic direction in a dense core, a growing angular perturbation in the vacuum exterior, and a short-wave failure in a radiation history that passed the original test. These are results for specified equations and limits. No physical star or cosmological signal has been observed in this model.

![Kinetic eigenvalues in a core and local angular growth outside a source](figure.svg)

## What decides the result

The [previous checkpoint](../LAW-0235/README.md) found a radial branch with nearly Einstein-like forces after changing the interaction by one quartic term. [Agent B #507](https://github.com/prabhatg/no-time-physics/pull/507) reproduced the branch and asked if its angular problem persists after imposing the constraints. In units of the common hub take T=2GM_body/(p m²R_L³) as the dimensionless mean load, with R_L the visible areal radius.

| Challenge | Result | Strength |
|---|---|---|
| Original trace link at a moving center | Geodesic displacement and metric square completion recover the physical two-scalar matrices. Positive signs require local trace (ρ−3P)/(pM²m²)<15.375. | Analytical principal reduction, symbolic checks and conditional inequalities |
| Quartic interaction at a smooth center, T=10 | Kinetic determinant below −1645, gradient determinant above 220 | Interval bounds on the weak core Hessian |
| Quartic exterior at T=10 | .4830078 < Im ω/q_hub < .4830080 for an angular growing mode, with positive temporal block | Interval determinant bracket after Einstein response elimination |
| Cold compressible model, central T=100 | Surface load 30.47 places that exterior shell at 1.45 stellar radii | Numerical profile, two step sizes |
| Same radiation mixture at E/p=10.36560 | Minimum short-wave restoring ratio changes from +.02338 to −.06122 | High-precision numerical action reduction |

## Why varying the two coefficients is insufficient in this class

In the weak static limit with finite, nonsingular limiting maps, high load forces Bδ²=1, where B=a₃+a₄ and δ is the fractional change from leaf to hub radius. A positive vector kinetic coefficient then forces opposite signs for the leading scalar kinetic and gradient diagonals. A separate dilute calculation shows that at least one scalar moves faster than visible light in the angular direction for any fixed identical link coefficients. Thus the joint region with screening, stability and subluminality relative to visible light on the entire connected asymptotically proportional profile is empty. The [two arguments](family.md) have different assumptions. Faster propagation alone does not establish instability.

The cosmological boundary could instead force a physical relative time map different from unity. No theorem here excludes that escape, a different interaction, or singular limiting maps. The physical local cutoff, full stellar matching and global quartic curvature supremum remain unresolved. [Solar light and orbit estimates](star.md) are counterfactual diagnostics of a failed solution.

## A useful result for the next model

A visible clock and an independently calibrated visible density measurement can recover a hidden radiation load without sending a message between the metrics. The original and quartic laws can fit the same two inputs yet predict visible normalized curvatures .82626 and .74273. Their [interval predictions](bridge/README.md) remain separated at ±1% input error in that example. A dilute example loses discrimination at ±.01%. The test is conditional on the homogeneous dynamics and material standards. No order-only clock or length scale was derived. The manuscript remains on hold.
