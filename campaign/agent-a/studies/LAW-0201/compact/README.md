# A global charged dressing with a visible line in two full-support controls

**Certified inequalities under the analytical reductions here.** In the compact face disk a product of factors can sample arbitrarily distant links and still fail. To keep a normalized two-step reading of .01 the required interaction degree on the cut links grows at least logarithmically with depth. The physical isolated upper edge in that disk remains open.

In two other compact ensembles a coherent average of paths with correlated velocities gives a unit-norm dressing and a charged two-step reading above .18 at **every** depth. Both have strictly positive conditional link densities. They match the plaquette and each other's work at separations one and two. One has a nonzero Coulomb tail, the other has screening. They use an immobile charged field and a different link law. These controls separate spectral visibility, force and mobility.

[Plan](plan.md) · [Force extension](control.md) · [Lean](Global.lean) · [Z3](guards.py) · [Exact and Arb checks](check.py) · [Replay](replay.sh)

## 1. Arbitrary range in the actual disk

Keep the [LAW-0200 model, cut conventions and local lemma](../../LAW-0200/compact/README.md), including both bulk plaquette calibrations, 256 replicas and d=1.51. A cut r from fine sup-radius 2r to 2r+1 uses the outward crossing links of the first spatial slice. Take **all** cuts 1≤r<R. Fix all other links. Their arbitrary involvement in the detector factors below is allowed. Assume a spatial dressing D=UH with covariant unit phase U and invariant amplitude H≥0, 0<Z=E|D|²<∞. Extend the phase covariantly at zeros. Let U and H each be products of measurable factors of their respective types.

On the union of the cuts, join links occurring together in a phase or amplitude factor, or together in a Wilson square or matter route. Let q bound the largest **closed** neighborhood size, including each vertex itself. This concerns the final factorization, not the fan-in of a circuit computing it. Geometric range can be as large as the box. Even a fully coupled factor within one cut can be used if we skip that cut.

For each fixed exterior use joint Haar Fourier labels k on **all** retained links with probabilities |Û(k)|². Each cut has Σ kᵢ=1 on the support by its independent gauge rotation. Translating U in coordinate i and dividing by its original value leaves a unit function on the closed neighborhood alone. For a simultaneous translation of any subset at graph distance above two from i, the two ratios have disjoint inputs and the combined ratio is their product. Haar averaging and Fourier uniqueness therefore make kᵢ independent of that whole remote family. Apply the earlier local lemma on the label events kᵢ≠0 within each cut, with neighborhood budget q². If they all had probability ≤1/(4q²), avoiding every event in that cut would have positive probability. So select one index in each cut with probability above that level, using only the fixed exterior.

Keep a maximal subfamily at mutual graph distance ≥4. A ball of radius three contains at most q³ links and the original designations were distinct, so this leaves n≥(R−1)/q³ centers. Mark the closed neighborhood of each. No factor or interaction touches two marked patches. On any selected patch, with **arbitrary** other retained angles fixed up to null sets, the Haar mean modulus of U is at most 1−1/(8q²). Indeed the modulus of the integral in the central coordinate depends only on its neighbors. Its Haar mean square over those neighbors is Pr(kᵢ=0) by Parseval. Use Cauchy and √(1−x)≤1−x/2.

Restore the matter fields and use the [earlier incidence variable Bₑ](../../LAW-0199/compact/README.md). At each cut edge its exponential moment at 1/200 conditional on links and auxiliary variables is at most exp(380/200). We only need the one-edge case. The patches were chosen before this Gaussian integration. Let Y be the sum of Bₑ on their union. Jensen over at most nq links, padding by zeros, gives

    Pr(Y>nq t | links, auxiliaries) ≤ exp[(380−t)/200].

Outside that tail at least half the patches have sum ≤2qt. Now condition on all exterior variables including matter, leaving just marked links random. The tail flag is already fixed. The conditional law and the detector both factor across patches. On each good patch the variable log density is bounded in absolute value by q(102+2t), from at most six Wilson squares per link with coefficient ≤17 plus the matter sum. Hence the density dominates ε=exp[−(204+4t)q] times normalized Haar. By the phase bound, |E U|≤1−ε/(8q²) there. Rotating the patch mean of UH to the positive real axis and using (Re U)₊²≤(1+Re U)/2 gives

    |E[UH]|² ≤ (1−ε/(16q²)) E[H²].

Multiply across patches and apply outer Cauchy with E|D|²=Z. For the charged numerator the other endpoint times the two matter insertions has second moment ≤2Z by the conditional Wick bound. In the tail use instead conditional Cauchy on matter after fixing all links, and E|D D_T|≤Z. The charged denominator is ≥Z/d. For the static reading omit the matter fields. Thus at any coarse lag T≥2,

    max(|A(T)|, |C(T)|/C(0)) ≤ 3{ exp[−nε/(64q²)] + exp[(380−t)/400] }.

At t=3200 a reading ≥.01 requires **R−1 ≤ 448 q⁵ exp(13004q)** since exp(7)>600. For q=o(log R) take any fixed t first, then send t to infinity. Every such reading vanishes. Positive transfer implies loss of all weight in every bounded energy interval. The proof works on any retained subset of entire cuts, replacing R−1 by their count. A few exceptional highly connected shells do not suffice. The bound is asymptotic, with very large constants. It complements the earlier range and total-query bounds. The fully coupled construction below evades the degree hypothesis.

## 2. Matched compact controls

These are rivals outside the disk. Use coarse steps of two fine links. Generate horizontal data independently on every fine time slice. Each positive spatial fine link has independent wrapped noise with Fourier coefficients ρ^|k|, ρ=999999/1000000. The strictly positive density relative to Haar is (1−ρ²)/|1−ρ exp(iθ)|². For every aligned pair on a straight coarse rail add a random phase ±α to the first and its opposite to the second. Pair every axis line in this way with independent fair signs, even on lines away from the coarse sublattice. Take cos α=μ^(1/4)/ρ, μ=15/16 or 31/32. In bulk every spatial plaquette uses four independent signs. Coarse rail products cancel each added pair exactly. The pairing alignment is supplied and breaks fine translation symmetry.

For positive temporal links use independent wrapped noise of parameter h=μ^(1/4) exp(K/4), K=.01. Add a centered real Gaussian on each layer with spatial covariance K f(r) at fine Manhattan distance r, independent across layers and independent of other noise. Use f(n)=∫ tⁿ dν(t). Product autoregression covariances prove positivity at each t. Take either uniform ν on [0,1] or the three nodes (1±√(3/5))/2 and 1/2 with weights 5/18,5/18,4/9. They have the same moments through 5. A temporal plaquette has mean

    (ρ cos α)² h² exp[−K(1−f(1))] = μ.

Set wall-tangent links to one and apply independent Haar site rotations, held at identity on the wall. Bulk plaquettes exclude the pinned boundary. The wrapped noises give full support on every unpinned finite collection of links. In particular the earlier bounded-angle lift is unavailable.

For a charged but static matter field use independent standard complex Gaussian initial values at the coarse sites. At each coarse step advance each field by multiplying by its temporal transporter and λ=1/2 and adding independent complex Gaussian innovations of variance 1−λ². Use the orientation for charge covariance. The update is stationary even conditional on all links. There is no matter determinant weighting the link law. Coarse time transfer on the slice is positive. Before gauge averaging, the spatial noise redraw projects onto constants. The Gaussian update has nonnegative Hermite eigenvalues λ to the total polynomial degree. Random rotations commute with it and act on each charge sector by the corresponding temporal characteristic function, positive by Gaussianity and the wrapped coefficients. Independent site rotations project onto the gauge-invariant subspace of the enlarged slice including the spatial links, a positive compression. These arguments apply to finitely supported probes, with no claim about arbitrary spatial reflections.

## 3. A charged source made from correlated paths

Move along the first axis from the origin to the wall R coarse steps away. At column i=0,…,R−1 take one longitudinal step. Unless that reaches the wall, then take zero or one step in each of the other two positive directions in fixed order. Generate each transverse coordinate independently. Start a real position at zero. At step i add the velocity

    vᵢ = Σ_{j=0}^{⌊log₂ R⌋} (1/8)(7/8)^j X_{j,⌊i/2ʲ⌋},

with independent uniform X on [0,1]. The transverse lattice position is the floor of that real position. It moves by at most one and stays within the side walls. Use the coherent probe

    D = E_path [ U(path) ρ^(−2 length(path)) ],

where length counts coarse edges. Use exact path probabilities. At finite R these are volumes of rational polytopes by the floor constraints. This can require exponentially costly enumeration and precision. The random variables describe fixed coefficients, with no trajectory measurement performed. Before the Haar rotation E D=1. Under gauge rotation D acquires the endpoint character. For two independent paths sharing I coarse edges, independence and cancellation on shared links give

    E|D|² = E_paths ρ^(−4I).

Here the path distribution is chosen for an **exponential** intersection bound, not just its mean. Fix the entire first path. Let J count columns when the second path starts within one unit in both transverse coordinates of the first. Then I≤3J. Edges from different columns cannot agree. A shared edge within a column requires that proximity. Condition on all active and past velocity variables of the second path strictly before column i. At lag k in [2^(j+1),2^(j+2)) the next k steps contain a complete aligned block of size 2ʲ, untouched by this conditioning. Holding all other variables fixed, the target real position is uniform over a stretch (7/4)^j /8 in each coordinate independently. Thus the conditional probability of proximity is at most 576(16/49)^j. For lags zero and one use one. Uniformly in the history and the reference path the sum of these probabilities is at most

    B = 2 + 1152 Σ_{j≥0}(32/49)^j < 3400.

Consequently E binom(J,m) ≤ B^m by expanding over increasing column indices. Given the prefix through any marked start, sum the conditional probability of the next marked start. Iteration, including the initial sum, gives the result. With z=ρ^(−12)−1, 20 B z < 1, hence

    E|D|² ≤ E(1+z)^J ≤ 1/(1−B z) < 20/19.

The same estimate gives a unit-modulus alternative V=D/|D|, using the straight string at zeros. In the unrotated law |V−1|≤2|D−1|, so E Re V ≥ 17/19. This avoids a small norm at the cost of a nonlinear global phase. Exact route averaging and projection are assumptions, not an efficient detector proposal.

## 4. What is and is not measured

For the unit phase the transfer reading at T≥1 is

    C(T)/C(0) = |E V|² [ λ h² exp(−K) ]^T,

where the mean on the right precedes gauge rotation. Temporal charge transport cancels the two endpoint gauge rotations. The static test omits λ. For D replace |E V|² by 1/E|D|². Both have charged visibility ≥.18 at T=2 uniformly in R. Thus in each control a bounded-energy line survives in every subsequential wall limit, at mass −log λ−2log h+K. The residual norm has transfer eigenvalue zero. A straight string instead gives an extra ρ^(4R). Independent fair transverse increments in the coherent D construction fail too. At column n their exact collision probability is binom(2n,n)²/16ⁿ ≥1/(4n) for n≥1 by induction. Thus E I diverges, as does the norm of D, defeating its normalized reading. This last control does not test its phase projection.

For a static rectangular loop of coarse sides r and T the two spatial rails contribute ρ^(4r). The work after taking long time is

    W(r)=−4 log h + 2K[1−f(2r)].

At r=1,2 the two controls agree exactly. For uniform ν the limit of r²[W(r+1)−W(r)] is K. For the discrete law the limit is zero by the support bound t<.9, though every finite increment is positive. At r=128 the normalized difference r[W(2r)−W(r)]/K exceeds .49 in the uniform law and is below 10⁻⁸ in the discrete law. This extends the [earlier force rival](../../LAW-0197/compact/README.md) to a charged dressing with finite spectral weight. The two controls agree with each other on the stated work and with the disk on μ, without asserting that their work matches the disk. The .194267 bulk disk floor and .388534 independent-pair floor remain unchanged. A finite upper bound for that disk needs a uniform lower overlap in its own measure.

## 5. Return the same paths to the actual disk

[Exploratory precision challenge](cost.md) after the full-support controls. Keep exactly the same coherent D and the same coefficients. Use the single-slice version of the [LAW-0197 contour](../../LAW-0197/compact/README.md). For two fixed paths take every column r=1,…,R−1 where their longitudinal edges differ. Select the first fine link of the first path's longitudinal edge in each such column. These links cross the required cuts because the other coordinates are at most r. The second path never hits that fine edge and its integer exponent in the ratio character is one. There are at least R−1−I selections, one at most per cut.

All earlier row and total-incidence bounds hold with this subset. In the absence of a matter propagator insertion there is no prefactor from an inverse matrix. Thus the absolute disk mean of the character pair is at most exp[−δ(R−1−I)] even if the exponent is positive. At either calibration the single-link damping is above .0017. Reduce it deliberately to δ=.000080 to retain the intersection moment. Since I≤3J and 3400[exp(3δ)−1]<5/6, the mean exponential cost is below six. Lengths are at most 3R each and ρ⁻¹²−1<.000013. Hence in the disk

    Z = E|D|² ≤ 6 exp[−δ(R−1)] ρ^(−12R) < 7 exp(−.000067R).

This is a bound on the unprojected source **before normalization**. It does not give an upper bound on the phase V's overlap. In particular the proof for projecting onto the unit circle in the rival no longer works. The contour bounds and moment argument also apply for this pairwise estimate when R is small.

There is a direct preparation cost. Estimate the complex source by K independent single-character draws with ordinary importance weights. Allow the sampling probabilities pⱼ to depend on the observed links, but require full support on the nonzero coefficients aⱼ. Each draw at fixed links has second moment Σ |aⱼ|²/pⱼ ≥ (Σ|aⱼ|)² by Cauchy. To achieve integrated mean square error ≤Z, independent averaging therefore needs

    K+1 ≥ (Σ|aⱼ|)² / Z > exp(.000067R)/7

for these paths since Σ|aⱼ|≥1. **Any** absolutely summable charged Fourier dressing retaining C(2)/C(0)≥.01 in this disk needs K+1≥exp[.0034(R−1)]/200 in this sampling model, by the two-slice bound of LAW-0197. Both exceed a trillion at R=10⁶. These statements concern this unbiased preparation, not a general lower bound for joint coherent circuits, direct phase evaluations, adaptive stopping or estimating just a sign.

## Verification

Lean checks the greedy cover count given its budget, good-block count, dyadic alignment, product expansion step, geometric iteration, spectral split and two cost implications on integer ticks. Z3 checks real scalar guards. The [exact verifier](check.py) checks aligned blocks through 2048, common-edge geometry, exhaustive diffusive controls up to four columns, moment matching, tilt constants and Arb calibration intervals. The M [rows](check.log) give M, temporal static factor, charged two-step floor, mass and work at r=1,2 in lower ticks of 10⁻⁸. The first Lean draft used unavailable list product notation and was replaced by explicit recursion. Fourier, Gaussian, graph, stochastic and limiting arguments above are analytical reductions outside Lean.

All steps use supplied time layers, box geometry, pitch and gauge preparation. The available measurements are charge and loop records. A fundamental metric with identical records is allowed.
