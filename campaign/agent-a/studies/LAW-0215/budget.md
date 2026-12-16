# Three different costs

[Primary forecast](plan.md) · [Exploratory sharp bound](sharp-plan.md) · [Late valence forecast](review-plan.md) · [Lean](Budget.lean) · [Results](budget.log)

## How many ordinary links?

**Analytical, numerical checks.** With a top event in a Poisson process of intensity n, let T cut off coordinate depth in a chosen rest frame and set a=√(πn/24). At time depth τ a predecessor at radius r has link probability exp[−a²(τ²−r²)²]. Change variable to σ=τ²−r² and integrate first over √σ≤τ≤T. The expected valence is

    π n ∫₀^{T²} e^(−a²σ²) [T√(T²−σ)−σ acosh(T/√σ)] dσ
        ∼ π √(6n) T².

After dividing by T², the bracket is bounded by one and tends to one, giving the coefficient by domination. At n=1 and T=2,4,8,16,32 the ratios to this asymptote are .447, .786, .929, .978 and .993. A [finite diamond](records/README.md) uses invariant endpoint separation T instead and has leading valence one quarter as large. Its subleading logarithm does not turn the leading area growth into a log. An infinite expectation alone need not imply infinite valence almost surely. Here one can also boost a fixed bounded test region of positive link probability into disjoint rapidity ranges. A sequence of equal rapidity steps is mixing on Poisson configurations since compact regions have vanishing overlap under large boosts, up to a null hyperplane of measure zero. Approximate general events by bounded regions and apply ergodicity to the test. Almost surely infinitely many regions succeed.

An exposure diamond suffices for finiteness. No value of T is selected. In particular identifying T with an inverse Hubble rate and inserting a Friedmann equation would import both geometry and dynamics. Unmarked Poisson counts still have variance nV and relative noise 1/√(nV), consistent with a prerequisite for count-fluctuation cosmology. The [vacuum mark obstruction](../LAW-0214/cuts/README.md) excludes real covariant future momentum marks. Neither the sign nor the normalization of a fluctuating gravitational source follows. The normalized generating functional at zero source is unchanged and an independent volume term is free. The earlier cancellation of two equal complex scalars against one Dirac determinant for flat free vacuum contributions does not cancel a positive stress cut or determine the remaining cosmological constant.

## A sharp ultraviolet cost even with a supplied clock

**Analytical theorem with Lean integral steps.** Normalize the target stress measure to probability and put M_j=∫t^j dμ, D=M₂>0 and M₃ finite. Write J(Q)=M₁−H_g(Q)=∫t²/(t+Q)dμ. Use units with lower squared frequency 1. On [1,R] require

    |Q(E Σ wᵢ exp(−√Q τᵢ) − J(Q))| ≤ δ,    0<δ<D.

Use the same real weights at every Q. They may depend on the entire configuration or auxiliary randomness, independently of the test source. The contact is fixed. Take the measure of configurations and one distinguished strict predecessor, integrating by E Σ at a typical top. Its spatial and temporal marginal is dominated by n times Lebesgue volume in the past cone. A Poisson top satisfies this. General stationary intensity alone is insufficient, as [the independent challenge](variance/README.md) shows. W=E Σ wᵢ² is the expected conditional variance on independent centered unit-variance marks. It need not measure variance for a correlated field.

Set g(τ)=∫₁ᴿ exp(−√Q τ)dQ. By Budget.target, D−M₃/Q ≤ QJ(Q) ≤ D. Thus ⟨w,g⟩≥A=(D−δ)log R−M₃(1−1/R). Moreover

    ‖g‖² ≤ 8πn ∫₁ᴿ∫₁ᴿ (√Q+√P)⁻⁴ dP dQ ≤ (8πn/3) log R.

Here the cone slice is 4πτ³/3, and extending P over the positive line gives ∫₀^∞ 2y/(1+y)⁴ dy=1/3 at y=√(P/Q). Tonelli applies to g², and finite W ensures absolute Fubini for the mixed term. For A>0, Budget.sharp integrates a completed square, yielding

    W ≥ A² / [(8πn/3) log R].

The trivial bound zero applies for A≤0. A fixed rule with finite local W and absolutely summable exterior damped at some frequency also fails. Start above that frequency, restrict to a fixed cone neighborhood, and subtract a bounded integrated exterior error by exponential decay. A sequence of redesigns needs a uniform exterior estimate for this local version.

For discrete checks take Qᵢ=4ⁱ and fᵢ=Qᵢ exp(−√Qᵢ τ). The Gram entries are bounded by 8πn QᵢQⱼ/(√Qᵢ+√Qⱼ)⁴, at most 8πn times 1/16 on the diagonal or 4^(−|i−j|) off it. If all N readings are ≥d≥0 then Budget.gram and ratio give W≥Nd²/[8πn(1/16+2/3)]. No positivity assumption on the update enters.

**Sharpness in the temporal relaxation.** Give the reader a preferred time depth and use Poisson intensity n. Put k=4πn/3 and F(τ)=∫t^(3/2) sin(√t τ)dμ. Its Laplace transform at √Q is J(Q), by absolute integration. The sine bounds give |F|≤min(Dτ,M_{3/2}) and |F−Dτ|≤M₃τ³/6. For b=δ/(1+log R), u=√(2b/(DR)), discard depths below u and set

    w(τ) = [1−(δ−b)/D] F(τ)/(kτ³)    for τ≥u.

The omitted scaled transform is at most QDu²/2≤b. Budget.cutoff proves the error bound after attenuation. Squaring and integrating gives W=[1−(δ−b)/D]²[D² log(1/u)+O(1)]/k. Hence the optimal leading cost per log R is **3(D−δ)²/(8πn)**. At t=n=1, δ=.1 the Arb bounds per log R at R=10³² are [.0946759,.1060856], bracketing the asymptote .0966866. Here the sharper lower integral uses log((R+1)/2) and the constructive upper uses |sin τ|≤min(τ,1). This construction supplies external time and has no claim to covariant spatial transfer.

The coefficient resembles [LAW-0214](../LAW-0214/density.md) because both costs integrate short-scale response in four dimensions. That study minimized a mean retained density at fixed absolute error. Here the variable is squared row weight at fixed scaled error over an expanding band. Neither log measures the infrared valence above.
