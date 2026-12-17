# A minimum charged cost for each gauge tolerance

**At the central input, requiring a gauge gap below .01 is incompatible with the nominal 9.6071674847×10¹⁸ GeV⁴ cost ceiling.** The looser .25 criterion has survivors. Under that ceiling the best central absolute gap lies between .05395292 and .05401095, allowing the five colored masses to vary independently. This is an analytical optimization bound with Arb enclosures in the specified running model.

[Plan](design.md) · [Bounds and witnesses](bounds.py) · [Results](bounds.log) · [Coefficients](../gauge.py) · [Interval integrator](../interval.py). Run `bash replay.sh`. Nominal cost ceiling supplied by the parent after the first frontier calculation. Threshold searches and the choice of dual weights are exploratory. Their final certificates apply to every schedule in the box.

## Scope and results

Use the [LAW-0264 all-winding class](../../LAW-0264/flavors.md) with at most six Dirac multiplets and its anomaly, scale, light-state and quartic screens. Its necessary surviving tags are DUUQQL and DDDQQL. Here the calculation starts from those two tags. Use xᵢ=αᵢ⁻¹ at 91.19 GeV, ln scale t, and the two-loop gauge plus one-loop top truncation, with no other Yukawa feedback, finite jumps or higher-loop shifts. Require xᵢ>5, first x₁=x₂ between 10^15.5 and 2.435×10¹⁸ GeV, and |g|=|x₃−x₁|<ε at that crossing. The cost A=Σ dᵢ mᵢ⁴/(16π²) includes L at 1100 GeV, with d=3 for D and U, 6 for Q, 2 for L. All colored thresholds are ≥30 TeV. The parent quartic test is A/(2G⁴)≤.1, G=1555850 GeV, amply passed by every displayed witness.

| Initial x₁, x₂, x₃ with y_top=1 | ε | Infimum A in 10¹⁸ GeV⁴ | Witness D, each U in TeV | Meeting in 10¹⁶ GeV |
|---|---:|---:|---|---:|
| 59, 29.57, 8.47 | .25 | 2.84074–2.84181 | 76.658, 86.470224 | 1.24912 |
| 59, 29.57, 8.47 | .01 | 12.6513–12.6566 | 111.837, 126.152136 | 1.47836 |
| 58.95, 29.62, 8.37 | .25 | 11.3968–11.4014 | 108.940, 122.884320 | 1.30190 |
| 59.05, 29.52, 8.57 | .01 | 3.14540–3.14665 | 78.678, 88.748784 | 1.41833 |

All witnesses are DUUQQL with both Q at 30 TeV. The gap-bound witness for A≤9.6071674847×10¹⁸ has D=104.34877 TeV, U=117.70541256 TeV and A≈9.607165825×10¹⁸ GeV⁴. The input stresses show that one corner defeats even the loose test under that ceiling, while another permits tight meeting. They are separate inputs, with no probabilistic weight. These statements concern a supplied ceiling on A. Extra matching terms, changed field content, a different torsion convention or refitting the diagonal masses could change that ceiling.

## Enclosing all threshold schedules

One colored threshold above 200 TeV gives A>3.03×10¹⁹ GeV⁴ by itself. For all smaller costs, every unknown threshold lies in [30,200] TeV. Let h=y_top², l=ln h. The differential equations are

    xᵢ′ = −bᵢ/(2π) − Σⱼ Bᵢⱼ/(8π²xⱼ) + cᵢ h/(32π³),
    l′ = −Σⱼ dⱼ/(2π xⱼ) + 9h/(16π²).

Here dⱼ in the running equation are the three top gauge coefficients. The code integrates the parent state (x,1/h). In (x,l), every off-diagonal derivative is nonnegative. Each extra active species decreases or preserves every component of the vector field at a common state, since its additions to b and B are nonnegative. Therefore the solution with every threshold at 30 TeV bounds the three x and l from below and the solution with every threshold at 200 TeV bounds them above. This is the cooperative comparison argument obtained by considering the first component to cross an ordered barrier, using a strict infinitesimal perturbation before taking its limit. It works across each switch by continuity. The positive solutions on the two bounding trajectories keep the intermediate states in a compact regular domain.

Arb encloses both fixed schedules using the inherited sixth-order Taylor steps with Picard boxes. An additional short tube per step contains each full trajectory segment by strict inclusion. Componentwise hulls cover the intermediate solutions, reversing the fourth coordinate when taking its reciprocal. DDDQQL never reaches x₁=x₂ below the cutoff in this mass box. For DUUQQL the hulls certify positive x₁−x₂ to 10¹⁵ GeV, negative from 5×10¹⁶ GeV, with strictly negative derivative throughout the intervening interval. We include even meetings below the high-scale gate in the lower bound, then enforce that gate on witnesses. Numerical root estimates only center the Arb brackets.

## Derivative including the moving crossing time

For one log mass s, the fixed-time derivative w=∂(x,l)/∂s starts at its threshold with F_before−F_after, the difference of the vector fields there. Subsequent evolution is w′=Jw where J is the Jacobian in (x,l). No further jumps occur because the other thresholds are held fixed. Equal masses permit either one-sided order since the switch increments add independently. A line crossing several coincidence planes may also be subdivided into smooth segments. The code encloses the initial vector over the entire threshold region. It uses a hull of extreme Jacobians there and permits the active fraction of every step to vary independently from zero to one. This includes any actual onset. Later all steps use the full Jacobian. For each tube, the strict enclosure w_start+[0,Δt] J_tube w_tube ⊂ interior(w_tube) justifies using the tube throughout, then the integrated endpoint obeys the corresponding interval formula. The positive h is obtained directly from the reciprocal of the parent fourth variable.

At x₁=x₂ the hitting-time correction gives

    ∂g/∂s = w₃−w₁ − [(F₃−F₁)/(F₁−F₂)](w₁−w₂).

Take the hull over all steps which could contain the event. Central derivative intervals rounded out are [.14520,.15380] per D, [.23638,.24774] per U and [−.34326,−.31704] per Q. Raising Q increases cost and decreases the signed gap. The sign matters since the optimization needs only the necessary condition g≥−ε.

## Convex dual bound

For a witness with Q at the mass floor, let A₀,g₀ be its price and gap. For each remaining threshold use pᵢ=3mᵢ₀⁴/(16π²), uᵢ=ln(mᵢ/mᵢ₀). Integrating the derivative inequalities along the line in log masses bounds the increase of g by Σ max(sᵢ⁻uᵢ,sᵢ⁺uᵢ) for the derivative endpoints sᵢ⁻,sᵢ⁺. Q can only decrease it. A increases by at least Σ pᵢ(exp(4uᵢ)−1). For any positive τ the maximum over all real u of

    τsu − p(exp(4u)−1)

is p(v ln v−v+1), v=τs/(4p). Take the larger maximum for the two endpoints of each interval, and sum to obtain P. Consequently

    A ≥ A₀ + τ(g−g₀) − P ≥ A₀ − τ(ε+g₀) − P.

Choose τ=4Σpᵢ/.635 near the central combined derivative. This is a feasible dual weight regardless of its optimality. For the supplied cap C we instead rearrange to −g≥−g₀+(A₀−C−P)/τ. Direct witness bounds complete both brackets. The arbitrary continuous mass result uses no extrapolation from a scan and no assumption of pair degeneracy.
