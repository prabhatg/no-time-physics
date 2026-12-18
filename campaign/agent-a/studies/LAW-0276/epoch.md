# A first-exit bound for white action marks, including gravitational feedback

[Design](plan.md) · [Parent records](hits.csv) · [Arb evaluation](epoch.py) · [Output](epoch.log) · [Lean](Budget.lean) · [Z3](order.py)

**At the three joint RMS ceilings of LAW-0275, the probability per start of reaching ΩΛ between .65 and .75 is below 3×10⁻¹⁰⁰ on the 1/128 grid.** This tests the homogeneous signed model over the finite history from ln a=−24. It includes feedback of the sampled expansion on the cone size. No rare-event Monte Carlo extrapolation is used.

## Which hypothesis is being excluded?

Use the [parent homogeneous pressure rule](../LAW-0275/signed/README.md), no constant density, conserved ordinary radiation and dust, increasing a, and the Gaussian limit of independent signed action marks. Denote the ordinary expansion by H_B²=a⁻³+R a⁻⁴, R=1/3400. Work in units with a=1 today and the present dust term equal to one. Use the enclosed comoving observer's full past cone of proper four-volume V. Let W be standard Brownian motion in V. Set

    H²=H_B²(1+r),   r=β W(V)/(3H_B² V),   ΩΛ=r/(1+r).

Keep only expanding histories through the observation. A stop counts as a failed start. The model has one constant β≥0 and the same marks at every epoch. The pressure impulse of LAW-0275 conserves energy at the homogeneous level. A transfer prescription that changes H_B or the constraint is outside this result.

Impose the three [published protocol diagnostics](../LAW-0275/cmb/README.md) as joint RMS requirements on β, using the same fixed thermal reference before and after electron annihilation and the matter-radiation reference at last scattering. They give .0298666, .0246290 and .00783007, respectively. The last uses (1+z_eq)/(1+z⋆)=3401/1091 as in the parent CMB calculation. We round **up** to .00784 in the proof. These are expansion budgets equivalent to the stated half-species yardstick, not independent likelihoods. A full stochastic light-element network, perturbed recombination and a different energy receiver could change the gates. A rare path satisfying three realized measurement cuts is a different question from a population passing all three RMS gates.

All 17 primary confirmation hits are in the archived records. Their actual β range is .146433–.210924, or 18.70–26.94 times the recombination limit. Finding zero compatible hits is weak by itself. A second weak argument would treat W(V)/√V as standard Gaussian after selecting V from the same history. We avoid that step.

## Continuous comparison

For a fixed dust and radiation cone ending at a, write N=ln a and define

    q(N)=1/(aH_B),   g(N)=a³/H_B,
    V_B=(4π/3)∫_{−∞}ᴺ g(s) [∫ₛᴺ q(u)du]³ ds.

Since H_B(b)≤H_B(a)(a/b)² for b≤a, the past volume is at least that of a radiation history anchored at H_B(a). Direct integration gives V_B≥8π/(1680 H_B⁴). Thus C_B=1/(3H_B²√V_B)≤√(1680/(72π))=2.725295 rounded up. On a prescribed ordinary background the present .65 amplitude is at least 30.42 standard deviations at the allowed β. Looking at the first time a path leaves an ordinary neighborhood gives a stronger type of guarantee.

Let L=.95. The target implies r≥13/7>L. At the first exit |r|≥L, the entire earlier history has H≤√(1+L)H_B. The initial prehistory is the radiation continuation of the archive. It also satisfies this upper bound. The four positive time factors in V imply V≥V_B/(1+L)². At the very first exit it follows that

    |W(V)|/√V ≥ L/[β C_B(1+L)].

This argument also catches a path that previously approached collapse. It makes no assumption about the geometry after exit. β=0 trivially gives no hit.

## Why the archived step rule is covered

The [simulator](../LAW-0275/signed/ensemble.cpp) computes V at the end of a step h before using the new noise to decide H. It holds H/H_B fixed at the last value, advances conformal time with midpoint q and adds the new shell at half that step. For an earlier bin the contribution to V is its midpoint g times h times the cube of its midpoint-to-end conformal distance, with the appropriate feedback factors. This representation follows by expanding the four shifted moments in the code. Because the innovation is independent conditional on the past, these increments can be coupled to one Brownian path.

An explicit conservative lower estimate is V_grid ≥ exp(−9h)V_B/(1+L)². To see this, integrate the ordinary volume in the variable u=s+h for −∞<s≤N−h. For s in a grid bin with midpoint m, u is within 3h/2 of m and lies beyond the right edge. The grid contribution includes **all** later bins. The ordinary log slopes of q and g lie in [.5,1] and [4.5,5]. Hence g(m)≥exp(−7.5h)g(u). The sum over later bins bounds the distance from u below up to exp(−h/2) per factor. For s before the grid start, radiation weights dominate the ordinary ones at s, and the earlier start only lengthens the path. Integrate, including the factor (1+L)⁻². Dropping the final bin in this comparison only drops positive contributions. The estimate applies at the initial point too. Thus on the primary grid C_B may be replaced by 2.824, including exp(4.5h).

## Probability without selecting the volume

The radiation launch has V₀=(8π/1680) exp(−192)/R². Up to first exit, total conformal span is at most exp(h/2)/√[R(1−L)] by q≤a/√R, including the initial radiation segment. As a≤1, V≤(4π/3) times the fourth power of this span. Consequently

    log(V/V₀) ≤ 192+2h+log[280/(1−L)²] < 22000 log(1.01).

Take 22000 geometric intervals [v,1.01v]. By Brownian reflection and the two-sided union bound, the probability that |W(u)|/√u ever reaches z in one interval is at most 4 times the standard normal upper tail at z/√1.01, bounded by 2 exp[−z²/(2·1.01)]. Use all intervals whether visited or not. No independence across intervals is needed. At h=1/128, z≥22.0136. The exponential bound yields 2.858×10⁻¹⁰⁰ rounded up. Using only z>22 with the Mills ratio gives a per-interval upper bound below 13×10⁻¹⁰⁵, as used in Lean. The same exponential proof gives 7.36×10⁻¹⁰⁸ for continuous integration, 3.39×10⁻⁹³ at h=1/64 and 5.35×10⁻¹⁰⁴ at h=1/256. This is a mathematical bound on the ideal Gaussian rule. No probability claim concerns a particular deterministic pseudorandom stream or arbitrary short-time regularization.

Lean proves the target implication, excursion and gain inequalities, an abstract finite union inequality and the final tail comparison given the interval premise. The integral comparison, Brownian coupling, reflection and Mills inequalities are analytic. Arb bounds the numerical constants. Z3 checks reduced inequalities independently.

## Prior and growth costs

Any amplitude prior supported on the allowed interval inherits the same probability cap. For uniform β on [0,1], [0,.1] or [0,.01] the prior mass passing all amplitude tests is .0078301, .078301 or .78301. Multiply the bound by that mass for a simultaneous per-start event under the original prior. The target is a window on the density fraction. Its probability is not the likelihood of the BAO data.

At fixed reference geometry the late transfer relative to white noise must increase by more than 14.04 even to have RMS .30 at β=.00784 with the optimistic radiation coefficient. Equivalently the physical fractional response must grow from ≤.01631 to .30. A stationary change of variance cannot do this while keeping the early gates. A coherent bias supplies an independent constant as [tested previously](../LAW-0275/sky/README.md). The present two-field detector does not turn its output into a new vacuum term in the action. Swerves alone cannot receive its sign changes. We therefore stopped the stochastic proposal before launching another ensemble.
