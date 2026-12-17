# Agent B's dual challenge and the actual two-scale optimum

[Initial forecast](plan.md) · [Controls](solve.log) · [Rate optimum](bracket.log) · [Joint follow-up](ratio-plan.md) · [Gap](ratio.log) · [Lean](Dual.lean) · [Replay](replay.sh)

**Conditional theorem.** Keep the [LAW-0211 five-group family](../../LAW-0211/gravity/README.md) with its fixed charges, masses (including the fitted 53.94 GeV group), photon, two exact normalization integrals and one arbitrary measurable filter per matter row acting on both current and stress. Assume intensity equals the first shear moment ρ and causal momentum is .0652038379215 times its fourth root in tower units. Then

- **1.47798388327 < min ρ < 1.47798388331**. A feasible filter attains its own dual bound. The minimum causal momentum is between .13255112598 and .13255112600 M_P.
- **1.16902 ≤ inf(p_c/p_g) < 1.169200231**, where p_g is the paired crossing of the *same* filter. The gap is between **16.902% and 16.9201%** of the paired momentum. This second enclosure does not prove that the rate optimizer minimizes the ratio.

[Agent B #459](https://github.com/prabhatg/no-time-physics/pull/459) correctly improved the trial rate dual. The [control](solve.log) certifies 1.47795837452 at w=6, g=15.758314. Using the old .118 upper bound for p_g still leaves slack, even with the exact rate optimum. The charged [rivals](../gravity/README.md) change the admissible rows and evade this theorem.

## An attained dual bound

Use the prior notation B=8 log(2)/3, P=1/3, Z=4π·137.036, M_P²=B/(2π). Photon shear is P on [0,1]. In each matter row let r=J/(tT), with J=cβ+dβ³, T=jβ³+hβ⁵, β²=1−a/t and squared threshold a. Integrals below sum over matter using measure T dt. A feasible f takes values in [0,1], integrates to B−P and satisfies ∫fr=Z. Its ρ is P/2+∫ft.

For w>0 define L=w(r−g)−t and select F=1 where L>0 and 0 elsewhere. The dual lower bound is

    D = P/2 + w[Z−g(B−P)] − ∫ max(L,0).
    ρ−D = ∫(F−f)L ≥ 0.

At any feasible F this proves equality with the infimum and attainment of the dual supremum. [Bang.sharp](Dual.lean) proves the integral result with cost=t, gain=L and common integrated cost plus gain w[Z−g(B−P)]. Infinite-rate competitors cannot improve a finite candidate and can be omitted. No abstract interior-point assumption is required.

In each row r=(c+dβ²)/[(t−a)(j+hβ²)] decreases continuously from infinity to zero. The heavy Dirac derivative has the required sign by y(1−y)<(3−y)(5−2y), y=β². Scalars cancel y and the light numerators are nonincreasing. Thus F is the interval from a to a unique edge u. The [Arb code](solve.py) checks signs around Newton proposals for x=u−a using

    (g+(x+a)/w)x[ja+(j+h)x] − ca − (c+d)x.

At fixed w, increasing g shrinks every interval continuously. At fixed g, increasing w expands every interval. Consequently g(w) enforcing shear exists uniquely between the bracketed endpoint values throughout the final w interval, is continuous by strict monotonicity and continuity, and is increasing. The charge along it is continuous. Opposite charge errors at the two ends [certify](bracket.log) an exact root by Bang.recover. This uses no monotonicity assumption on charge along the curve. The edges throughout are bounded by crossing the extreme g and w values. Integrating to the upper edges gives a primal ceiling. The dual at a single multiplier pair gives the floor. This establishes equality analytically with a certified enclosure of the common value.

## Bounding a ratio without fixing its denominator

Set Q=(.0652038379215/R)²√ρ for trial ratio R. The paired reading multiplied by B is the integral of K=12Q²/[(t+Q)(t+4Q)] including the photon. It increases strictly with Q. If it exceeds B/20 at this Q, the actual ratio exceeds R. As a function of ρ each kernel is a positive multiple of s/(a+b√s+cs) with nonnegative coefficients and s=ρ. [Symbolic differentiation](shape.py) checks concavity on s>0.

Fix w=5.85179884 and g=15.751021, even if the resulting F is not feasible. For ρ in [d,e], use the largest kernel K_e to bound the signal lost from F. For λ≥0,

    ∫fK ≥ ∫FK − λ(ρ−D) − ∫F max(K_e−λL,0).

The photon is added unchanged. Bang.waveLoss supplies the pointwise inequality. The right side plus photon minus B/20 is concave. Positive endpoint bounds suffice by Bang.chord. The [interval evaluator](ratio.py) uses the exact shear primitive for the reference signal. It bisects each row's support recursively up to depth 16, dropping a cell when K_e(left)−λL(right) is negative. Otherwise the leaf uses the cell width times the positive excess upper bound times j+|h|. Extending the last cell to the upper edge enclosure only adds a nonnegative allowance.

The first chord [D,2] with λ=.02 passes at 1.168 and fails to certify 1.169. Exploratorily split at 1.5 using λ=.029 below and .02 above. At 1.16902 every endpoint passes. The first endpoint fails at 1.16903. For ρ≥2 use monotonicity and the [previous light-row slack argument](../../LAW-0211/gravity/README.md) at ρ=2. In that calculation the edge r=16.052+t/10⁴⁰ approximates r=16.052 from below in t. The omitted surplus is bounded by 10⁶/10⁴⁰ because all 15 edges are below 40 and each density below 20. The tail margin exceeds .0079. Finally the feasible rate minimizer's crossing lies near .113369055631 M_P by bracketing the exact kernel at the extreme edges. Its ratio gives the upper bound on the infimum.

The [shape checks](shape.log) and four Lean declarations support the analytical reductions. The row assignments, continuity arguments, integral primitives and numerical enclosures are outside the Lean kernel. The replay requires the parent Mathlib and Python environment. The seven copied generator files are hashed. Early debugging replaced a failed attempt to apply narrow edge brackets to an entire g interval with separate monotone endpoint evaluations. All ambiguous or failing final trial bounds remain in the logs.

This stress moment is an imposed event-rate proxy. Identifying it with a renormalized gravitational vacuum source would require an additional argument. Time, volume, lengths, Fourier probes and Planck units are background inputs. A fundamental metric with the same records is allowed.
