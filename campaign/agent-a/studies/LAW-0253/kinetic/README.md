# Can many cohorts reverse together?

For the two apparent high density bursts in [LAW-0252](../../LAW-0252/dynamics.md), keeping each birth momentum changes the answer dramatically. The new collisionless sign-current calculation still transfers about 11% of the initial energy scale into fields and carriers near the roll. Both runs keep that energy largely inaccessible to the assumed annihilation channel. Neither the earlier burst nor its absence in a more complete plasma is established. The replacement tests the one-velocity assumption, leaving the background clock and wavelengths in place.

## Canonical memory

Keep the [parent](parent.cpp) units and Schwinger rate S. Use a=exp(N−46), x=mt, A=G⁴, n₀=√2 mG²/g, d=M_c n₀/A. Set X=a²b/k, D=a²e. Then X′=ae. A carrier born at rest at label z=X_birth in the rotating polarization plane stays at fixed propagation coordinate. Its signed physical momentum obeys p′+hp=A e/n₀. Thus

    p=(A/n₀)(X−z)/a,   d𝒩=a³ S dx,   n_phys=n₀ ∫d𝒩/a³.

A pulse at a single z can return to rest. Two distinct z cannot do so together. Indeed paired comoving masses w at z₁ and z₂ retain at least w|z₂−z₁| in absolute comoving momentum units at *every* X. For all stored cohorts V(X)=∫|X−z|d𝒩 is minimized at a weighted median. The charge-weighted momentum vanishes at the mean. Distinguish that cancellation from the current, proportional in the ultrarelativistic limit to the imbalance of counts on either side. Two equal opposite streams have vanishing momentum and finite energy. The spread persists under the common force, with redshift and without any implication of thermodynamic irreversibility.

Use U/A=V/a⁴+d∫d𝒩/a³ in the feedback. This upper approximation to the exact massive energy at fixed labels errs by at most the rest term. The derivative sign(X−z) approximates velocity away from thin mass layers. Small energy error does **not** bound pointwise current error or the error of the self-consistent trajectory. We use the matching radiation plus dust trace. A balanced search tree stores prefix sums of weight and weighted z. For a Maxwell step at fixed a use midpoint X′=D/a and D′=−(k²X+J)/a with J the secant of V. This conserves (D²+k²X²)/2+V in exact arithmetic. The solver iterates the secant equation, monitoring total energy including expansion work. Split off the scalar–electric rotation, rest-cost injection at X and RK4 drift. Initial seed at q=.1 inherited. No collision term or entropy conversion in the evolution.

## Numerical falsification attempt

[Initial plan](plan.md), [initial grid](runs.log), [post-score refinement](extra.md), [phase check](density.md), [refined grid](refined.log). Correct one prior assumption in the plan. Case 7 has no usable tight parent trajectory. The [parent tight rows](../../LAW-0252/plasma.log) in cases 8 and 14 stop at x=456.75 and 446.43 with peak n_phys of 2.21 and 4.80 million GeV³. Their deposited radiation peaks of .00511 and .00989 A include the hidden share. They are failed integrations.

|Case|Level|First return x|Spread at mean / A|Minimum / A|Peak n_phys GeV³|Peak field / A|
|---|---|---|---|---|---|---|
|7|4|444.47|.01700|unmeasured|.0000791|.00815|
|8|16|458.23|.00428|.00414|.0001031|.02496|
|9|4|none|—|—|.0001036|.03008|
|14|16|448.64|.00627|.00627|.0001148|.04123|

Returns are interpolated sign changes of charge-weighted momentum above n_phys/n₀=.01. All 18 runs reach 480 with maximum normalized matter balance residual below 4e−12. Initial levels 2→4 fail the 2% pre-return field peak test for 8 and 14, which motivated levels 8→16 with a larger step budget and a changed comoving weight cut (1e−19 versus 1e−50). Both field and field-plus-carrier peaks pass there. The spread itself varies by about 3% in case 8. Later return counts for 14 change from 7 to 5. Do not use these calculations as converged predictions of timing or reversal multiplicity. The refined signVariance column is 4F(1−F) at the mean, F the fraction at or below the mean. It approaches the two-stream maximum 1. [Path samples](paths.log) list case, requested x, actual x, q,l,Y,V_scalar,N,b,e,n_phys,U/A,P/A.

## Conditional bound for a continuous birth distribution

Each monotone X sweep deposits at most sup(a² S/|e|) per unit z by change of variables. Use the zero limit at e=0. Let K be the sum over sweeps. Annihilation can remove weight. Absent scattering or other sources the surviving comoving column density is ≤K, so at |p|≤M_c the physical number density is ≤2 n₀ K d/a². There is a useful conditional control on the sign approximation. At fixed continuous labels, integrate the velocity difference on each side of X. With r=|X−z| the integral of 1−r/√(r²+a²d²) from zero to infinity equals ad. Hence the absolute error in the physical number current (before multiplying by charge) is at most 2 n₀ K d/a² as well. This estimate compares the two currents on the *same* distribution. Amplification by the nonlinear field response remains open.

For |X| and |z|≤.5, integrating 1/ε at ε²=p²+M_c² on |X−z|≤1 gives

    I=∫dn_phys/ε ≤ 2 K n₀² asinh(1/(a d))/(a² A).

Extend the assumed parent contact kernel to σv=λ²/(16π ε₁ ε₂) for unequal incident energies, massless final channels, no inverse reaction or stimulation. Each incident particle sees one available target sign and species, one quarter the total distribution. Summing loss of energy over all four incident streams gives visible power density λ² n_phys I/(64π). Including the hidden coefficient .04, any single-particle hazard is bounded by (λ²+.04) I/(64π M_c). This continuation assumes uncorrelated momenta and identical distributions up to the sign.

Take λ=1, M_c≥200 GeV, a≥.09 after seeding, K≤10⁵, n_phys≤.0002 GeV³ over an interval of at most 480/m. The [Arb enclosures](check.log) give I<5.062e−13 GeV², integrated hazard <.001257 and integrated visible energy density <9.55e−18 A before dilution. With only the mass, duration and number caps the weaker I≤n_phys/M_c still gives <1.89e−11 A. This weaker version also applies to discrete cohorts. The sampledCeiling_A column is the right-endpoint sum using the instantaneous weaker expression.

The envelopes were chosen after seeing trajectories. In refined 8 and 14 the sampled Ksum is below 5200 and |X| below .24. Ksum adds maxima sampled at injection, splitting on observed electric sign changes. Unresolved sweeps can invalidate the estimate. The continuous bound does not apply literally to numerical atoms. No interval enclosure of a trajectory, cap persistence under collisions, or validation of the Schwinger source follows. A resolved massive current, transverse excitations, inhomogeneous scattering and radiation channels could all change the result. No thermal crossing, relic prediction or experimental likelihood is obtained here.

## Reproduction

Run `bash replay.sh` or `bash replay.sh --skip-lean` using the campaign environment with MATHLIB_ROOT set. Replay checks frozen inputs, rebuilds the refined solver and compares the trajectories and arithmetic logs byte for byte. Exact numerical comparisons require matching compiler, math library and architecture. [Lean](Cohort.lean) proves 13 local identities and inequalities, including the discrete work identity under exact update equations. [Z3](check.py) checks four impossible configurations and two controls. Arb checks the four arithmetic ceilings at 128 and 192 bits. The integral derivation is analytic, the dynamics numerical. No proof covers the C++ solver.
