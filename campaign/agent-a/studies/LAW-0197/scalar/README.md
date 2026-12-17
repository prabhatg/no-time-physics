# A sign obstruction with unrestricted scalar photons

**Certified finite-volume inequalities, conditional on the form argument below.** Retain the LAW-0196 fixed charged-particle model and remove the photon cap entirely. At h=1 the moving binding exceeds the rest binding by **more than 1%** in all three rings. A relativistic energy difference at common momentum cannot increase. This excludes a rescue by **any common cone speed and additive mass shift** with positive rest energies in that kinetic test. It leaves open interaction-dependent finite-volume corrections, changes in charged particle content and the infinite-volume limit.

[Crossed charged-pair extension after B's new review](crossing/README.md) · [Frozen design](plan.md) · [Additional tests](extension.md) · [Scores](scores.csv) · [Lean](Tail.lean) · [Z3](guards.py) · [Independent checker](check.cpp)

| L | h | B₂/B₀ | Rest fit, regime score | Momentum-one fit, raw kinetic score |
|---:|---:|---:|---:|---:|
|32|1|1.01209–1.37534|1.46905–1.99272|1.50212–2.03788|
|48|1|1.01227–1.37569|1.46931–1.99321|1.50238–2.03838|
|64|1|1.01230–1.37572|1.46935–1.99326|1.50242–2.03842|
|32|1/2|.79076–.79968|1.18617–1.19994|1.12919–1.14191|
|48|1/2|.83785–.84772|1.20081–1.21508|1.19617–1.21025|
|64|1/2|.84689–.85696|1.20327–1.21758|1.20904–1.22339|

**Certified.** The h=1 scores exceed the earlier three-quanta values near 1.400. At h=1/2 the rest fit uses the periodic target since κℓ<10. All six standard speed, gap and derived clock tests fail. The alternative fit imposes E_single(1)=√2 on the same shifted lines without using the rest mass. It predicts a rest mass .9608–.9614 at h=1 or .9875–.9876 at h=1/2. Its score uses the measured rest threshold in a kinematic comparison, without finite-volume subtraction. The energy ruler has a supplied Hamiltonian and the ring pitch is prescribed. Both remain compatible with a fundamental metric.

## Model and reductions

Keep W=8 and the rounded LAW-0196 scalar with two charged labels, kinetic energy w(i)=acosh(3(cosh(a)+2)/(2+cos(2πi/L))−2)/a rounded down to 10⁻¹⁰, a=π/4. Set b(i)=1/√w(i) rounded down to 10⁻⁵. At fixed charge number m=1 or 2, the charge diagonal is w(i)+d_s for tag s. Each oscillator contributes w(q). Emission sends i to i−q, flips the tag and contributes −h b(i)b(i−q)√((n_q+1)/L), with its adjoint. All momenta are cyclic with physical step 8/L. X counts photons plus excited tags and its parity is conserved. Both single parities are used in the independent edge T and odd parity in the pair E. The [grid and trigonometric verifier](grid.py) and [periodic test](periodic.py) are inherited from LAW-0196.

At equal shifts, the two single sectors are equivalent by a tag flip. In each pair occupation at a fixed ordered pair of momenta there are two allowed tag assignments. Each edge acts on these with a permutation. The vector with equal amplitudes on both assignments reduces exactly to the spinless problem. Replacing two-component amplitudes by their norms can only lower the quadratic form by Cauchy with nonpositive hopping, so no lower energy is missed. This reduction depends on retaining all tags and charges of a given parity. It fails near a cutoff on X. Uniform photon truncations used in the proof preserve all these assignments.

Remove the common shift during the calculation. Add it back once per constituent. Check every split of T in integer ticks. The rest minimum is certified at zero, and even two resting charges plus one extra free oscillator cost more than either comparison edge. Thus additional free photons cannot lower T. The bound uses independent reservoirs for separated charges. Let B=T−E. At P=2 compare B₂ with √(T₀²+4)−√(E₀²+4), replacing the target by the previous periodic bubble for κℓ<10 in the primary fit. A common speed changes 4 to 4c² in both roots. For positive rest energies the difference cannot exceed B₀ by the difference-of-squares identity. [Lean](Tail.lean) proves the cleared algebra and [Z3](guards.py) checks the real inequalities. [Scores](score.py) check 100 B₂ > 101 B₀ with adverse endpoints at h=1.

## Infinite tail

For any photon truncation and candidate energy ≤U<6, let δₙ pay for transitions above layer n. An edge can spend diagonal credit on its child by Young's inequality. At layer n>0 and for each of m possible absorbing charges and each of n photon occurrences, assign

    [gₙ + n(w(q)−1) + m(w(p)−1)]/(mn),     gₙ=n+m−U−δₙ.

Here p is the charge momentum after emission. The sum consumes all the available kinetic excess. In comparison with LAW-0196 we can increase the charge coefficient from 1 to m. Group r identical photons before applying Young. The r credits cancel the squared occupation multiplier. With unshifted diagonals or any nonnegative shifts, it suffices to take

    δₙ₋₁ ≥ (n m² h²/L) max_i Σ_q b(i)² b(i−q)²/[gₙ+n(w(q)−1)+m(w(i−q)−1)].

**Proved algebra.** At n≥25 if δₙ≤8 then gₙ>0 and 4n/gₙ is bounded by 8 for m=2, with n/gₙ≤8 for m=1. Induction from zero at any upper cutoff gives δ₂₄≤8. [Integer proposal](bound.py) and the independent C++ verifier propagate the budget down through all 24 layers without an assumed terminal tag restriction. Every lower endpoint is checked below U. Subtracting the loss from the top retained diagonal gives a lower bound and plain compression gives an upper bound. At fixed volume there are finitely many modes and bounded finite matter matrices. Linear bosonic coupling is infinitesimally form bounded relative to photon energy by Cauchy and the number estimate. Finite occupations form a core. The variational limit therefore preserves both inequalities. This functional-analytic passage is a stated reduction.

[Main certificates](levels.csv) list L, inverse coupling, retained count, single lower and upper energies at momenta 0,1,2 and, for each of 0 and 2, pair and threshold endpoints followed by the minimizing lower-edge index. Energies use 10⁻¹⁰ ticks. [Sharper endpoints](tight.csv) use four explicit photons to tighten the pair rest floor and moving ceiling only. The numerical [solver](solve.cpp) proposes positive amplitudes rescaled by √(Lⁿ∏ n_q!). The independent checker reconstructs sorted configurations by combinatorial ranks. It verifies every component against integer lower and upper multiples of the amplitude. Positivity of the lower difference follows by weighted diagonal dominance, and the upper inequality gives a variational trial. Main and tight residual tolerances are 10⁻⁸ and .0002. The maximal cleared products are below signed 128-bit capacity from L≤64, h≥1/2, w≤5, n≤4 and scaled amplitudes below 1.1×10²⁴. All-photon enclosures are substantially wider than these residuals.

## Why two different bare constants cannot evade the rest fit

**Certified conditional argument.** Suppose both single rest energies are one. The vacuum trial requires each d_s≥0. Use a large finite photon cutoff with both ground energies ≤1.01, possible by convergence. For one normalized ground state write ψₙ for its layer components. Eliminate from the top down at the actual eigenvalue. The positive layer Schur block Dₙ dominates gₙ I with U=1.01. The same edge estimate yields V†Dₙ⁻¹V≤δₙ₋₁ I. Thus ψₙ=−Dₙ⁻¹Vψₙ₋₁ gives a squared norm ratio at most δₙ₋₁/gₙ. Above 24 this is at most 1/2, hence the sum of all higher norms is at most the layer-24 norm squared. [Rational recursion](norm.py) gives vacuum probability >.5949 at h=1 and >.9240 at h=1/2. Flip the tag of the ground state with costlier vacuum label into the other sector. The interaction is unchanged. The diagonal decreases by at least .16 times the bare splitting, even allowing every nonvacuum component the adverse sign. Letting the cutoff increase contradicts equal energies for any nonzero fixed splitting. Hence the common additive rest calibration exhausts the two-label additive fits.
