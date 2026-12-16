# Can two observers share one regulated vacuum stress?

[Protocol](plan.md) · [Bath and noise follow-up](extension.md) · [Lean](Cones.lean) · [Axioms](Cones.log) · [Z3 and Arb](cone.py) · [Log](cone.log)

**The homogeneous rule needs a spatial completion.** Take the [LAW-0228 retained balance](../../LAW-0228/vacuum/README.md), which sums the drivers in an observer's past and clips the result to an energy budget. Apply it to constant regions separated by opposing null signals. If only vacuum and massive dust carry stress, the fourth region generally cannot take the retained value. A product rule gives a conserved alternative. A change of matter composition can hide the difference from gravity.

This independent test uses the parent density and counting calibration. It probes a thin-front completion on a prescribed Minkowski background. Local density values are assigned at the receiving events. No integrated energy is attributed to an entire four-dimensional cone. The incoming records share an initial history, then gain separate labeled increments and finally their union. The clock, arm volumes, causal orientation and propagation geometry are supplied. The density statistic uses counts. No duration or distance is derived in this module. A fundamental metric with the same records is allowed.

## Local conservation at a front

Use signature +−−−, planar symmetry, no transverse velocity, c=1 and

    T = M u⊗u + X g,     u=(cosh θ, sinh θ,0,0).

M>0 is matter rest energy density and X is vacuum density. Allow arbitrary local exchange and number change. No wall stress, supports, incoming heat or singular layer are included. In coordinates x⁺=t+x and x⁻=t−x,

    T⁺⁺=M exp(2θ),    T⁻⁻=M exp(−2θ),    T⁺⁻=M+2X.

Across x⁻=0, the distributional conservation condition is continuity of both components with a minus index. Across x⁺=0 it is continuity of the components with a plus index. Thus a vacuum rise a costs **2a of rest density** and causes recoil. It must satisfy a<M/2. The limiting null outflow at equality lies outside this timelike class. A homogeneous time step instead conserves coordinate energy across a spacelike cut, giving a different rule. This calculation neither invalidates the homogeneous ODE nor extends it covariantly to arbitrary pasts.

## Two intersecting fronts

Start in the common past at rest with (M,X₀). Arm A crosses x⁻=0 and changes vacuum by a. Arm B crosses x⁺=0 and changes it by b. Their rest densities are M−2a and M−2b. The future region inherits T⁺⁺=(M−2a)²/M from A and T⁻⁻=(M−2b)²/M from B. Their product is the square of the final dust density. Since T⁺⁻ remains fixed, the unique positive dust solution is

    M*=(M−2a)(M−2b)/M,
    X*=X₀+a+b−2ab/M,     θ*=½ log[(M−2a)/(M−2b)].

[Lean](Cones.lean) verifies the rise limit, product implication and incompatibility with any nonzero pair of additive changes. Conservation and tensor interpretation are analytical. For a=b=M/8 the retainer without volume dilution requests a rise M/4, whereas the dust solution gives 7M/32. With b=−a it requests zero, whereas dust gives M/32. The silent arm b=0 agrees. These examples are inside the budget. Neither clipping nor changing the sign of the lower wall repairs this obstruction.

**Construction.** For arm functions A(x⁻), B(x⁺) initially zero, store the two received records and set R=1−2A/M, S=1−2B/M. Use MRS for the new rest density, X₀+M(1−RS)/2 for vacuum, and ½ log(R/S) for rapidity. Then T⁺⁺=MR², T⁻⁻=MS² and T⁺⁻ is constant. The two divergences vanish even with smooth fronts. This supplies an exact conservative update on null rectangles with R,S>0. If positive vacuum is required, also restrict RS≤1+2X₀/M. Additional clipping in the fourth cell would require more stress. A and B can each be functions of a retained raw arm history, with unapplied balance recorded separately. Combining the applied changes is nonlinear. No kinetic cost for copying those histories has been derived.

**What a gravitational meter misses.** Let d be the requested vacuum value minus X*. In the repaired rest frame, allow dust M*−4d and an isotropic massless bath of energy 3d and pressure d. When 0≤4d≤M*, this matches *every component* of the stress, including transverse pressure, after raising the vacuum by d. [Lean](Cones.lean) checks energy and pressure. In the equal-up test Z3 gives dust 7M/16 and bath energy 3M/32. For d<0 a positive kinetic bath cannot supply negative pressure in that same frame. More general tension or boundary flux remains possible. This is a conserved total stress decomposition with adjustable conversion. A microscopic emitter and thermalization law remain open. A non-gravitational density or composition reading is essential.

## A quantitative overlap gate

The following design separates the raw retained target and the pure dust repair when X is independently readable. It does not identify the missing stress by itself. Take X₀=y=.7210138631, M=y/.685−y=.3315611195. Use the parent's N=.1230803430709/(1.1776×10⁻⁶¹)⁴. Each arm contributes an independent Poisson count K of mean Ns with s=.01. Define Z=(K−Ns)/√N. The crossing of the ideal fronts adds no further volume. The arm records represent finite batches of earlier events delivered by those fronts. The arm changes and the final retained change before clipping are

    a=(Z_A−ys)/(1+s),   b=(Z_B−ys)/(1+s),
    c=(1+s)(a+b)/(1+2s).

The comparison uses the frozen upper benchmark y+M. All qualified values are also below the incoming total on either single arm with dust recoil. The supplied batches approximate neither a smooth cosmological cone nor a Poisson population confined to a zero-volume surface.

Qualify histories with .035≤|a|,|b|≤.075 using both raw counts. Then |c|≤.15. Even the uncorrected final rest-density requirement M−2c exceeds .03156. Each edge considered alone admits a timelike match, but the two matches give different final flows. The magnitude of c−(X*−y) is at least

    2(.035)²/M − .15 s/(1+2s) > .00591869.

[Arb](cone.log) evaluates the two arm-band probabilities with the [finite Poisson interval allowance](../../LAW-0223/vacuum/README.md) below 1.59×10⁻¹¹⁴ each. The negative and positive bands have probabilities above .142656 and .131817. The joint gate occurs with probability **above .0753355 per attempted history**, exceeding the frozen .01 target. The certificate relies on independent exclusive increments at fixed shared past. A hidden common driver could change the joint rate. The conditional algebra for recorded a,b remains testable.

Measure X₀, X_A, X_B, X_C and incident M independently of the count-based prediction, with absolute errors bounded by e=.0001. Form the residual

    X_C−X_A−X_B+X₀+2(X_A−X₀)(X_B−X₀)/M.

Its worst error is bounded by 4e+2[(4he+4e²)/(M−e)+h²e/(M(M−e))] < .000592 for h=.075, allowing correlated errors. Flag a qualified preparation with absolute measured residual above .005. Dust repair never flags. The raw retained rule flags every qualified case. Score unqualified histories zero before an independent symmetric 1% bit flip. For 5000 independent histories and flag fraction above .0469144 choose raw retention. The two Bernoulli means are .01 and above .0838288. The one-sided Hoeffding bound is below 1.21×10⁻⁶ per hypothesis (the actual integer decision is ≥235 positives). These are hypothetical independent patches, with every qualified reading available. If unobserved histories are scored zero the coverage argument needs a new lower bound on recorded qualifications.

For a mixture with retained fraction θ independent of the count draws and known qualification probability P, q=.01+.98Pθ. The flag-only information per attempt is (.98P)²/[q(1−q)]. Recording qualification as well gives P(.98)²/[q₁(1−q₁)] with q₁=.01+.98θ. Unknown composition, selection or false flags can destroy inference. In the identical-stress rival the metric record alone has zero information about the split. A decisive next test would resolve directed matter flux, bath energy and vacuum separately through the same crossing.
