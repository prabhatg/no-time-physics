# Exact common-reference agreement hides a slower charged state

**Certified counterexample under a positive spectral reduction.** Even with a 1% minimum ground-line weight, two theories can agree exactly at every calibration time, return the nominal charged gap at all four doubled windows and differ by more than 1% in asymptotic speed at P=2. A rational polynomial caps the amount of weight one can hide. An independent local construction keeps nonnegative position-space hops under weaker measurement conditions.

This mathematical review received the [previous assumptions](../../LAW-0201/band.md), soft charge, rest mass and momentum targets. The doubled-window challenge uses the parent’s times. These are adversaries for identification from positive transfer data. They use different kinetic laws from the parent Gaussian walk. None establishes that the parent’s full microscopic action allows both outcomes.

[Original local plan](plan.md) · [Cubic extension](extension.md) · [Stability](bounds.md) · [Doubled readout](window.md) · [Resolution](precision.md) · [Sparse extension](sparse.md) · [Lean](Delay.lean) · [Z3](guards.py) · [Replay](replay.sh)

## Records

Use a periodic 8³ torus of side 2π, pitch a=π/4 and temporal step h=1/8. A normalized accessible vector and a positive self-adjoint transfer give Euclidean records

    C(P,t)=exp(−Rt) Σᵢ wᵢ(P) exp(−Eᵢ(P)t),    Σ wᵢ=1,   wᵢ≥0.

R=1 is a common spectator energy, with R=0 control. Read U(t)=C(P,t)/C(0,t) and Δ(T)=log[U(T)/U(2T)]/T. Compare to √(1+P²)−1 within 1% for axial P=1,2 and T=1,4,16,64. R cancels when the signals are positive. Two vanishing readings do not determine a ratio. The true speed diagnostic is √(E_min(P)²−1)/P for rest energy one. A common rescaling of all energies couples both to the same uniform lapse.

## Exact sparse adversary

**Certified by rational interpolation and Arb.** Consider integer physical times

    S=(0,1,2,4,8,16,32,64,128).
    z=(1,.994,.9737,.9314,.8499,.7019,.4617,.1621,.000001),   y=1.019.

Solve Σ cⱼ zⱼᵗ=yᵗ for t in S. [Exact solution by elimination](sparse.py) has alternating signs beginning positive. With Z the sum of positive coefficients, law A gives each positive point weight cⱼ/Z. Law B gives y weight 1/Z and each negative-coefficient point weight −cⱼ/Z. Both are normalized by the t=0 row. Interpret x as an energy via E=√5−log x. All nine moments match **exactly**. A [separate verifier](independent.py) reconstructs the null vector by integer minors, checks all nine records and both weights, and verifies the speed bracket by rational inequalities. The [verified weights](sparse.log) at the two lowest energies are respectively .41101264 and .01086602 rounded. Both exceed 1%. True speeds are 1 and .98946713.

Here is one complete translation-invariant spectral realization. Use five internal channels and the same source vector e₀ at every momentum. In A let Eⱼ(P)=1−log(1−κ₀(P))/h−log zⱼ on axial modes using the positive-coefficient nodes and the dispersion below. Elsewhere replace 1−κ₀ by the cubic spatial symbol below with no hidden path term. Choose a constant orthogonal eigenbasis with first row the square roots of the A weights. At rest and P=1 give B exactly this same matrix. Only at the six axial modes of magnitude 2 rotate to a basis with first row the square roots of B weights and give B its stated energies. Define transfer by exponentiation. Both are positive definite. Thus C matches for **all** spatial displacements at the nine times, even with the spectator included. The energy offset mixture factors out of A’s ratio. Both give Δ(T)=√(1+P²)−1 exactly in all eight comparisons. Their soft speeds coincide using the same small-twist extension near zero. They use the same static charge sector below. This construction permits long-range spatial hopping, momentum-dependent mixing, and signed position entries. No claim about a local phase vertex follows from it.

**Dual certificate.** Among normalized rivals matching these nine moments, the probability at x≥1.019 is at most .01088764. The bound uses only that the calibrated comparison law has x in [0,1]. Form p(x)=Σₜ∈S bₜ xᵗ with p(zⱼ) alternating +1,−1. The power-to-Bernstein identity for xᵗ gives coefficient i equal to binom(i,t)/binom(128,t). Rational midpoint subdivision by de Casteljau on 18 panels bounds |p| by K=1.002 on [0,1] since Bernstein basis values are nonnegative and sum to one. All 129 power coefficients about x=1 are positive, so p≥1 further out and p≥p(y) throughout x≥y. Equal moments and tail mass w give

    K ≥ ⟨p⟩ ≥ w p(y) − (1−w)K.

[Lean](Delay.lean) checks the cleared implication and [Z3](guards.log) its real version. The attained weight is within .2% of this upper bound. The exploratory linear program suggested support locations. Initial z₉=.0001 failed the requested Bernstein bound at the endpoint. The smaller last node is a post-hoc repair. Only the rational witness is needed for replay.

**Discriminator.** At t=3 the B/A ratio differs from one by roughly 164 parts per million. The preparations are costly even at this early time. Under the ideal click model below at R=1, 4,672,321,794,126 independent trials are necessary by the affinity bound, and 16,856,460,736,811 suffice. This is for that single query. Other times and detector designs change the budget.

## Local charged alternative

**Analytic construction with proved propagation delay and certified inequalities.** Allow nonnegative finite-range hopping at flat links. The rates are chosen from two stencils. For a unit charge let Uᵢ be the periodic covariant translation by one cell, Kᵢ=Σⱼ cⱼ[I−(Uᵢʲ+Uᵢ⁻ʲ)/2]. At flat connection the symbol is κ(P)=Σ cⱼ[1−cos(jaP)]. Require

    a²Σ j²cⱼ=h,    κ(1)=1−exp[−h(√2−1)].

Stencil 0 uses lengths 1,2,4 and also enforces κ(2)=1−exp[−h(√5−1)]. Stencil 1 uses lengths 2,3. [Arb](model.py) solves these equations. All coefficients are positive with sum s<.14. Use a hidden path of 2d sites with nearest-neighbor Laplacian L and jump λ=3/25. Use stencil 0 everywhere in A. Use stencil 1 only at sites d through 2d−1 in B. Kᵢ act diagonally in internal position. Set

    K=Σ Kᵢ,    T=I−λL−K+K²−Σ Kᵢ².

The full one-charge transfer is exp[−h(1+R)]T. Charge acts identically on each internal channel. At flat fields the kernel has nonnegative entries. Single-axis jump weights acquire a factor 1−4s, two-axis paths have positive coefficients, and the diagonal is at least 1−3s+6s²−2λ. For arbitrary link phases 0≤Kᵢ≤.28I, so K²≤.84K. The upper bound is T≤I. The lower bound follows by completing the square

    T ≥ .52I−1.28K+K² ≥ (69/625)I.

The numerical constants here are exact decimals. Lean checks the linear implication and Z3 the polynomial inequalities. At soft momentum κ=hP²/2+O(P⁴) in every layer, giving unit limiting speed. The twist used to define this derivative is a calibration. A positive coordinate clock and a fixed metric can realize every record.

Couple the same charges to the instantaneous longitudinal energy q ρᵀGρ/(2a), q=1/8, with G the periodic inverse dimensionless spatial Laplacian, constant mode removed. Give the single charge an opposite static uniform background. Absorb the common self-cost qG(0)/(2a) into the unit rest calibration. Adding R represents the spectator apparatus. Static opposite point charges relative to coincidence require work q[G(0)−G(r)]/a. Both laws give the same .02647402 and .03317261 at one and two links, rounded. All static separations, conditional on this action, coincide. There is no transverse photon feedback here. In particular this is a finite-volume Coulomb comparison with q fixed by the action, not a measurement of a long-range limit.

Inject at internal site zero and read that same site. The transfer acts by nearest neighbors in depth and the changed term is diagonal there. [Lean](Delay.lean) proves that any such update, even time-dependent with arbitrary spatial states, gives identical projections for n≤2d steps. A difference needs d outward steps, one changed step and d returns. At n=2d+1 the axial difference, without the common factor, is exactly λ^(2d)(κ₀−κ₁). At P=0,1 all times agree.

**Certified six-layer case.** For d=3, [Sturm pivots and eigenvector recurrence](model.log) give the lowest visible E(2) as √5 versus 1.95013227, the latter with overlap .02226474 and speed .83711048. The final eigenvalue interval contains exactly one root by inertia, and the first component cannot vanish for positive off-diagonals. This six-layer pair is distinguishable by the extended windows. In [doubled readings](window.log), B approximates its own P=2 gap within 1% at T=16 and 64 but misses at 1 and 4.

Transverse momenta cannot lower an axial split’s energy because the extra y,z deficits change a diagonal entry by (2x−1)(y+z)+2yz≤0 for x,y,z in [0,.28]. Enumerating the eight axial splits gives equal noninteracting pair minima 2 and 2√2 at P=0 and 2. At P=4 the minima are 4.40574494 and 2.16567187. Include an opposite-charge interaction V(r)=−qG(r)/a by sandwiching the free tensor-product transfer between exp(−hV/2) factors. Since |V|≤qG(0)/a<.035748, the largest eigenvalue in each momentum block changes by factors within exp(±h·.035748), by the Rayleigh quotient with the inverse sandwich. Thus the interacting minimum energies at P=4 remain separated by more than two. These finite-box minima are distinct from an infinite-volume continuum threshold. No agreement of interacting P=2 pair energies is asserted. The P=4 minimizers split as 0+4, and the P=2 ones split as 1+1. Nonzero interactions need not preserve those splits.

## How much can the local law hide?

**Certified deep control.** At d=512 the charged source records through t=128 match, including every intermediate step. In [window.py](window.py) the walk discards only sites that cannot return in the remaining time. Both laws pass all eight doubled-gap tests within .48% yet B’s E(2) is at most 1.84517 by a Rayleigh trial constant on the remote half. The price is severe. In stripped transfer units, A’s band runs from b−4λ to b with b=1−κ₀(2). A top eigenvalue x>b in B has residue bounded by

    1 / T_d(1+(x−b)/(2λ))²,

where T_d is the Chebyshev polynomial. The squared polynomial has degree 2d and equal average in both models, with average ≤1 in A. The Rayleigh lower bound x≥1−κ₁(2)−λ/d makes the ceiling smaller than 10⁻²⁶¹. This witness does not pass the 1% residue requirement.

**Certified finite precision control.** Remove the path and use two unmixed channels with common source weights .98,.02. A uses stencil 0 twice. B replaces only the second stencil by a convex interpolation of 0 and 1 with coefficient .07773405 rounded, chosen so its E(2) is √5−1/32. The [true speed](precision.log) is .98249966. B passes all four gap tolerances at P=2 and equals A at P=1. At T=128 the gap test finally fails. This keeps nonnegative flat hopping and a 2% residue, at the price of approximate agreement.

## Detection and scope

For a minimum normalized pole weight ω in the numerator and denominator, the ideal single-window error obeys |−log U(t)/t−Δ_true|≤log(1/ω)/t by bounding each signal between ω and one times its leading exponential. The [duration limits](meter.log) show how weak this guarantee is at ω=.01. A known single line is a different hypothesis. A normalized transfer moment with second moment equal to the square of the first has zero variance and fixes the spectrum.

For a detector giving a click with probability C(P,t) and an observed failure otherwise, independent preparations and fixed closure, let H=√(uv)+√((1−u)(1−v)) for competing probabilities u,v. N trials have affinity Hᴺ. Total variation is at most √(1−H²ᴺ), so equal-prior error ≤.05 requires H²ᴺ≤.19. The likelihood test has each error ≤Hᴺ. [Meter checks](meter.py) use the six-layer case. At R=1 the best axial single-query affinity separation occurs at P=4,n=22 with necessary 85,718,246 and sufficient 309,248,015 trials. Restricting to P=2 moves the best step to 23 and raises the corresponding budgets to 2,549,033,037 and 9,196,214,901. The search covers n≤300. Later deficits 1−H are at most exp[−301h(1+R)] by the no-click term. This ideal detector assumes calibrated Euclidean probabilities and counts all absences. No automatic real-time measurement or hardware cost bound follows.

Run bash replay.sh. Decimal endpoints use 10⁻¹² ticks except first differences, affinity deficits, sparse click probabilities and Chebyshev ceilings in 10⁻¹⁸ ticks. Indices 0,1 denote A,B. Durations and lengths are background inputs throughout. The experiments do not exclude a fundamental metric with identical records. Uniform lapse matching is a common redshift convention, without a local stress prediction.
