# What happens if every receiver immediately relaunches?

[Plan](plan.md) · [Follow-up](repair.md) · [Lean](Delay.lean) · [Arb and Z3](check.py) · [Results](check.log) · [Replay](replay.sh)

**Finding.** Fresh launches from all layers can have the prescribed mean. Resetting the transmitter after every strictly timelike hop loses **93.59%** of a short two-hop test and **100%** of a three-hop test. More generally any fixed memoryless routing matrix between these layers with finite absolute one-step second moment loses the entire relative signal at large depth in a short window. This holds even for signed routing. A continuation bit suffices to avoid that obstruction under a weaker requirement on the initial state.

A denotes analytical steps, P specific proofs in Lean, C exact or interval checks. This is an independent internal attack on the relaunch proposal. The geometry, layer index, intensity, time and distance units are supplied. A fundamental metric remains possible.

## The short timelike gate

**A/P.** Use the independent [hard charts](../../LAW-0217/chart.md) with scales ℓᵢ=i^(3/4), i≥1. Write Λ for the total physical intensity, λᵢ=Λπᵢ, πᵢ=i⁻³/ζ(3). These are the probabilities of the layer of an ordinary typical site. Two timelike-separated events of the same layer have squared chord s with a b s≥2ℓᵢ² by integral lift pairing at heights a,b∈[1,2]. Thus s≥1/2 by [forbidden](Delay.lean). Take positive time increments ≤1/5 for two and three steps, or ≤3/(5n) for n steps. All vertices of a strictly timelike path, including its starting point, must have different layers since the total duration is at most 3/5.

Use the unit transfer density on each open future cone cut at time τ as a positive routing control. The continuum mass for n legs is Ωⁿ with Ω=π τ⁴/3. Equivalently select only regular initial timelike transmissions of the [free scalar](../../LAW-0220/field.md) at b=0, t=1 with one triggered fresh source at each arrival. These have a common negative sign per leg, with scalar factor −Φ(1,s)/(8π) strictly nonzero by the alternating series at s≤.36. Use its own signed continuum mass as denominator. All survival ratios below are unchanged. This is a resolved path measurement. It does not test the unperturbed endpoint sum.

For a fixed layer route i₀,…,iₙ with all indices different, conditioned on a typical event of layer i₀ the other layers have their ordinary independent laws. Multiplying by inverse destination densities 1/λⱼ on all successive legs therefore yields precisely the continuum integral in mean. The result need not hold conditional on a full record of surrounding points or silence. A route with repeated index has zero signal on this gate.

**C.** The smallest unused rule, restarted at each event, takes 1 to 2 and every other layer to 1. Hence a first leg always passes in mean. Two legs survive just for starting indices above 2, giving 1−9/(8ζ(3))≈.06410421. Three legs never survive. For a fixed start in layer 1 the second leg is already impossible. Z3 checks both classifications. Carrying the used set instead gives ratio one in mean for every depth and initial index. This explains why a whole history check is different from testing each fresh launch.

## How much reciprocal traffic is possible?

**A/P/C.** Normalize the one-leg outgoing mass to one per layer and let p=π₁≈.83190737. Suppose all route weights are nonnegative. The arrival mass of layer 1 is at most 1−p, so total variation distance from the launch population is at least 2p−1≈.66381474. This excludes balanced traffic and therefore ordinary detailed balance. The requirement here is identical incoming and outgoing Palm marginals. It is stronger than equality of unmarked continuum matrix elements after averaging.

Allow symmetric signed traffic Q with zero diagonal and row and column sums π. Traffic with both endpoints outside layer 1 sums to 1−2p. The minimum possible negative mass 2p−1 is attained. Set c=p−1/2, Q₁ⱼ=Qⱼ₁=πⱼ for j>1 with an additional c for each of j=2,3. Set Q₂₃=Q₃₂=−c, all others zero. Its total absolute mass is 4p−1≈2.32763. [Traffic](Delay.lean) and Z3 check the balance steps. This is only a one-hop repair. More generally on paths with n+1 distinct labels and normalized signed measure of net mass 1, requiring the same π at every position forces absolute mass ≥2(n+1)p−1. Indeed the sum of the n+1 indicators of label 1 is at most one on each path, and its integral equals (n+1)p. The positive part of the measure must have at least that mass.

## A quantitative obstruction for any fixed routing matrix

**A/P.** Let Pᵢⱼ/λⱼ be the coefficient multiplying each strictly timelike transition density. P is fixed across hops, independent of position and window. It never uses the diagonal, which is inaccessible on this gate. No row normalization or sign restriction is needed for the following argument. Define

    Z = Σᵢ πᵢ Σⱼ |Pᵢⱼ|² / πⱼ.

A finite second moment of the one-step sum of absolute weights at a Palm launch implies Z<∞. Indeed the square dominates the sum of squares, and the expected count of partners from layer j is λⱼ Ω. The lower bound on the second moment normalized by Ω² is Z/(ΛΩ). The same conclusion holds for any common fixed bounded timelike kernel nonzero in L² on this gate by replacing Ω in the unnormalized calculation with the integrated square. For ordinary signed sums one can instead condition on the start layer. Different destination layers are independent, and the variance of each integer count of mean μ is at least μ−μ². For ΛΩ<1 this bounds the variance divided by Ω² from below by Z(1/(ΛΩ)−1) for the unit gate. For nonnegative unit-normalized rows, subtracting one from the absolute second moment bound also gives a variance bound.

At τ=1/5, Λ≈1.96856, the smallest fresh rule has Z≈8.20206 and relative variance at least 2485.7. The symmetric signed example with Pᵢⱼ=Qᵢⱼ/πᵢ has Z≈83.5034 and relative variance above 25000 by the signed bound. [Arb](check.log) checks these constants.

For a short n-leg test the absolute value of the normalized mean is at most the sum of πᵢ₀ ∏ |Pᵢₖ,ᵢₖ₊₁| over distinct indices. Conjugate the matrix by the square root of the Palm law, Bᵢⱼ=√πᵢ |Pᵢⱼ|/√πⱼ, so its squared Hilbert–Schmidt norm is Z. If Z is finite choose N so rows i>N contribute ≤1/8 to Z. Multiply the first N rows of B by a fixed δ in (0,1] small enough that they now contribute ≤1/8. Denote the result by A. With gᵢ=√πᵢ, the sum of the discounted weights over **all** sequences of n edges is

    gᵀ Aⁿ g ≤ 2⁻ⁿ.

[Lean shrink and decay](Delay.lean) prove this by iterated Cauchy–Schwarz on any finite truncation with Σgᵢ²≤1, ΣAᵢⱼ²≤1/4. Letting the finite truncation increase gives the positive sum by monotone convergence. Each distinct path paid at most N discounts by [headDiscount](Delay.lean) and distinctness, so

    |normalized n-hop mean| ≤ δ^(−N) 2⁻ⁿ → 0.

The constants may depend strongly on the routing. This excludes a fixed tolerance below 100% maintained over every depth. It compares ratios to successively very small signals. The proof does not bound a specified finite-depth target without further quantitative assumptions. Two extensions clarify which changes of premise evade this argument.

**A, extensions of the bound.**

* For a fixed finite internal alphabet use states (i,a) and reference weights πᵢ/m for m symbols. Use the full matrix of transition magnitudes between these states. Finite one-step absolute second moment for each input symbol at an ordinary typical site still implies finite squared Hilbert–Schmidt norm, since summing squares of symbol amplitudes only decreases the absolute square. Each visited physical layer still pays at most one discount. Any initial probability on the symbols conditional on the site has a density ≤m relative to the reference. Summing over terminal symbols gives the same bound multiplied by at most √m by Cauchy. Thus a finite-state implementation with unlimited depth must give up at least one such hypothesis. A test of only the final signed projection need not control internal absolute noise.
* Consider nonnegative displacement-dependent routing with row probabilities summing to one pointwise. Average each row over the timelike unit gate of depth τ and call this matrix P(τ). Test n successive identical gates with nτ≤.6. Independent integration over the increments for distinct routes makes the normalized mean exactly their no-repeat probability for P(τ). To pass 99% at all such n and τ **requires Z(τ)→∞ as τ decreases to zero**. Otherwise take a sequence τ tending to zero with Z(τ)≤K, and extract a diagonal subsequence with all entries converging. For any fixed i, row mass outside the first L labels is ≤√(K Σ_{j>L} πⱼ / πᵢ) by Cauchy. Hence every limiting row still sums to one, and the limit matrix has Z≤K by finite partial sums. For each fixed n the probabilities of all finite label strings converge individually and the limiting probabilities sum to one. Truncating to a finite set of strings of limiting mass arbitrarily near one shows no-repeat probabilities converge as well. The limiting fixed matrix would pass 99% at every depth, contradicting the decay bound. By Jensen the actual normalized squared-weight cost is at least Z(τ)/(ΛΩ). This adds a diverging factor to the inverse-volume cost, without excluding integrable growth on shrinking windows or claiming a universal rate.

For nonnegative stochastic rows the failure of exact composition also has a finite cost estimate. If every path length passes exactly, the directed support is acyclic since any finite cycle would lose positive probability. Take the first N labels and put them in reverse topological order by removing sinks. For each row i its supported Palm mass dᵢ is at most the mass r already removed plus the tail above N. More precisely initialize r to the tail and add πᵢ after each removal. Row Cauchy gives Σⱼ |Pᵢⱼ|²/πⱼ≥1/dᵢ. [Lean toll and sorted](Delay.lean) sum πᵢ/dᵢ≥log(r+πᵢ)−log r, with the removal order extended by zero increments after N. Thus even just acyclicity on the first N labels forces Z≥log(1/π_tail)≥log(2N²/p) by integral comparison. For N=10⁶ this exceeds 28.50. Acyclic increasing routing i↦i+1 is a direct example with infinite Z.

## What one additional bit buys

**A/P/C, exploratory.** Route an initial strictly timelike hop from odd i to 2, from even i to 1. Continue each regular arrival j at j+2. A null first transmission stays on the same layer with the initial mode until the first regular step. The sequence of regular destinations on a history starting at i is

    j_k = 2k+1+(i mod 2),    k=0,1,2,…

[Lean fresh, distinct, shift and growth](Delay.lean) prove avoidance of the start label, strict increase, the local update and j_k³≤8(k+1)³. Thus every required layer remains independent along a given branch, with no list of visited layers. A bit for initial versus continuation mode suffices for this routing, assuming the current site already knows its unbounded label. The inverse-density product is bounded by (8/λ₁)ⁿ(n!)³, within the same factorial budget as the smallest unused estimate. Other physical registers, the propagation kernels and detector inputs are unchanged.

Resetting that bit at every receiver gives the same two- and three-leg failures as above, checked by Z3. Also, if the continuation mode were offered at a typical site, its standalone Z would contain Σ πⱼ/πⱼ₊₂=∞. The advertised noise bound concerns histories from fresh sources. The bit changes which state is affordable at which arrival. The analysis supports a history-dependent transfer with finite initial-source cost and rules out promoting that result to unrestricted interchangeable local resets in this class.

**Audit.** Eleven Lean theorems compile with Mathlib 4.19.0. An initial use of a reserved word for the shift theorem was corrected. The Palm and path decompositions, matrix expansion, infinite limits, signed examples, physical model and cost interpretation remain analytical outside Lean. No sampling or data collection was performed.
