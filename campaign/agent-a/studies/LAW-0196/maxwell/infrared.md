# What would a transverse correction have to do?

**Certified follow-up, conditional on a leading soft model.** Starting with the full static replacement, leave the rest energy and neutral branch fixed. Let a transverse correction lower only the independent moving edge by X. To pass at 1% requires X≥B₂−1.01 K. In units of the static origin shift C this is at least .754923, .835582, .938051 in the three cubes, respectively. These are necessary amounts. [Arb](score.py) uses the largest admissible K and C and the smallest B₂. This test was added after the static scores.

## Positive missing-mode model

At equal partition approximate a moving line by w(p−q)−w(p)=−v q_parallel and ω=|q|. The linear current is v with transverse fraction 1−u² for directional cosine u. In second order the energy denominator is |q|(1−vu). There is a factor 1/(2|q|) at the two vertices together. Two independent lines cancel the factor two. The reflected angular weight relative to e²/q² is therefore

    F(v,u)=v²(1−u²)/(1−v²u²).

For |v|≤.8 this lies in [0,.64]. [Z3](guard.py) checks the denominator and inequality and [Lean](Pole.lean) proves budget addition on lists in cleared ticks. Any positive reflection-symmetric missing spectral measure with total static weight C thus fails. A signed quadrature error need not obey this bound. For example weights 3 and −2 at angular factors .5 and 0 have total weight one and weighted response 1.5.

## Signed continuum comparison

**Certified coefficient under the following analytic reduction.** Keep the two-line approximation, assume leading soft cancellation for a localized neutral state and zero transverse correction for a stationary line. Define b=1−v². The continuum soft kernel satisfies

    F/q² = 1/q² − b/(q_perp²+b q_parallel²).

Use a heat regulator on each homogeneous denominator separately. For the integral minus zero-removed periodic sum, the finite part in a cube is C_b/ℓ. Change variables q=2πn/ℓ and use 1/d=π∫ exp(−πtd)dt on the positive half-line. With d_b(n)=n₁²+n₂²+b n₃² this gives

    4π C_b = ∫₀^∞ [t^(−3/2)/√b − Σ_{n≠0} exp(−πt d_b(n))] dt .

The heat cutoff tends to zero. Split at one and apply Poisson summation to the full Gaussian below one. The zero reciprocal vector cancels the integral density, and removing the original zero vector contributes one. Integration gives

    4π C_b = 1 + 2/√b − Σ_{n≠0} [
        exp(−πd_b)/(πd_b) + erfc(√(πd_{1/b}))/√(b d_{1/b}) ].

After the split both tails are absolutely convergent. For max norm m≥1 and .355≤b≤1.01, d_b≥.355m² and d_{1/b}≥.99m². Use erfc(x)≤exp(−x²)/(√π x) by integrating the larger integrand multiplied by t/x. Both terms together are bounded by 2 exp(−m²). Shell size is 24m²+2. From the first omitted shell m≥3 the sum is bounded by 104m² exp(−m²) using a geometric ratio below 1/2. [Arb certificate](ewald.py) uses five shells at the derivative and four on 64 overlapping b cells covering [.36,1]. The Gaussian transform and Poisson identity are analytic inputs to the finite verification.

[Certified ticks](ewald.log), in billionths. With v=w′(1) in [.710055523,.710055524], C₁−b C_b belongs to [.090631129,.090631130], or [.401404637,.401404638] of C₁. Subtract e²(C₁−b C_b)/ℓ from the moving gap after the **lattice** static correction. Even the residual correction still required to reach 1% exceeds .00003308, .00003047 and .00002510. The whole speed band obeys C₁−b C_b≤.64 C₁ by interval subdivision. A separate comparison uses C₁/ℓ directly to avoid equating continuum and lattice origin shifts.

These certificates test the stated soft model. They provide no estimate of higher recoil, a changing partition, neutral polarizability, finite wavefunction winding, charged dispersion renormalization or the difference between the soft model and the full finite dynamics. Those could change the conclusion.
