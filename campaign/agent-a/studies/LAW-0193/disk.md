# How to exclude an entire energy interval

**Analytical reduction with certified sufficient inequalities.** On the full LAW-0190 disk the physical neutral flavor correlator has a volume-uniform exponential majorant in the regimes below. In a stationary positive-transfer limit this excludes *any* positive spectral weight in the indicated open interval, even a tiny residue. In particular the 1.50 M test now succeeds at eight replicas on the two finest lattices and at sixteen through sixty-four replicas on all four, at both local electric settings. M is the bare line energy. A branch with a larger mass or zero overlap is not excluded.

[Design](protocol.md) · [Site improvement](refine.md) · [First table](bounds.csv) · [Electric extension](meter.md) · [Final table](tight.csv) · [Proposer](bounds.py) · [Independent verifier](verify.py) · [Lean](Shell.lean) · [Z3](guards.py)

## Setting and statement

Use the [parent action](../LAW-0190/stability.md) in finite principal restrictions with zero exterior corners and all incident gauge transports. The flat corner operator is H=m²+3(I−P)/2. P is the product of four one-dimensional steps (1,4,1)/6. Let A=H⁻¹, D its massless counterpart and G the conditional inverse

    G = [[H_U,−σ],[−σ†,H_U]]⁻¹ ,     σᵢ=m² sᵢ exp(iθᵢ),   0≤sᵢ<1.

The off-diagonal blocks in this expression are site diagonal. The full radial law in u=s² has density proportional to (1−u)^N exp(Nu−N m⁴u/g), g>0. Given the links U multiply that product law by det(G)^N. The absolute value of each charged path is bounded by its flat weight. In particular |H_U⁻¹|≤A entrywise. All switch expansions converge absolutely even at s=1 in a finite killed box since ‖m²A‖<1. A periodic massless zero mode would invalidate this argument.

Let Qₓ=G₁₂(x,x). Gaussian integration at fixed U as in [LAW-0191](../LAW-0191/proof.md) gives the normalized physical flavor bilinear covariance

    Cₓᵧ = E[G₁₁(x,y)G₂₂(y,x)] + N E[Qₓ conjugate(Qᵧ)].

Neither term can be omitted. For a deterministic auxiliary fraction q<1 write A_q=(H−q m²I)⁻¹ and J(i,j)=A_q(i,j)² pointwise. For the q values below the key entrywise bound, with ordinary matrix products, is

    |C| ≤ J + N m⁴ J Σ_{l≥0} (4N m⁴ J)^l J .                  (1)

This is independent of U. The q on the right is a comparison parameter. No site in the actual ensemble is cut off at q.

## Why the collective term needs a connecting chain

First fix U and **all radii**. Expand log det(G)^N about zero off-diagonal block. A term of length h≥2 is a closed sequence of h flavor switches with intervening charged propagators. Only even h occurs. Keep ordered sequences and both choices of starting flavor. Use the real part Φ of each term, since the total log is real. Its magnitude is bounded by

    b = (N/h) ∏ᵢ [m² sᵢ A(i,next)] ,

counting visits with multiplicity. Split exp Φ as exp(−b)[1+(exp(Φ+b)−1)]. Given the angles, independently activate this loop with probability 1−exp(−Φ−b)≤2b. The expansion is an exact mixture with positive weights. The sum of b is finite in the box. Given the active set, its angular density is a product of active factors against independent uniform angles, invariant under an independent common phase shift in each connected component of active loop supports.

Expand Qₓ and the conjugate Qᵧ into odd sequences with one more switch of one sign than the other. Each insertion goes from its external point back to itself. Join the switch sites of each insertion as one additional hyperedge. If those two hyperedges lie in different components, rotating one component kills the integrand. Otherwise take a shortest chain of active loops between them, allowing zero intervening loops if they meet. Nonadjacent walks on this chain cannot have common switch sites. Bound each monomial by its absolute value times the probability of connection. By a union bound over possible shortest chains of distinct loops, the probability for each specified chain costs at most the product of its 2b factors. This bound uses conditional independence **given angles**. The final radial expectation is under the original conditional radial marginal, with no conditioning on an activation.

Mark one shared site for each successive intersection. A Q insertion split at the marked switch has two arcs and costs at most m² at that mark. An internal loop has two distinct marks, since a common mark would shorten the chain. Sum over the incoming marked position, canceling h in b by cyclic relabeling. The outgoing position is accounted for by the two positive arc lengths. Two starting flavors and the activation factor give at most 4N m⁴ per loop after dropping s≤1 at each of its two marks. Every arc has at least one A step. The two arcs of Q can have coincident endpoints. Drop parity, mark restrictions and all but the disjointness of *internal* switches of nonadjacent walks. These are nonnegative majorants. Each remaining arc is a sum of products A, m²s, A, …, A. The direct Wick term has only two arcs and needs no chain. This proves (1) once all internal radii can be replaced by q and the remaining disjointness dropped.

## Replacing a full disk without discarding rare configurations

The elementary bounds D(0)≤2 and (D−A)(0)≤2m² log(1+1/m²) follow in infinite volume by writing r=max |kᵢ|/π, using H−m²≥r² and integrating with measure 4r³dr. Killing decreases the positive series, including their difference. The off-diagonal inverse requires at least one switch, so |Qᵢ|≤(D−A)(0). Thus varying s at one site at fixed angle changes the log determinant weight with derivative bounded by 4N m⁴ log(1+1/m²). Interpolate its coefficient from zero to one. For s or s⁴ the change of mean is bounded by a quarter of this oscillation, by the covariance inequality for two bounded variables. The prior factor exp(−Nm⁴u/g) only lowers moments. Hence, conditional on everything else, for j=1,4,

    E[sʲ] ≤ ∫₀¹ u^(j/2) (1−u)^N exp(Nu) du / ∫₀¹ (1−u)^N exp(Nu) du
            + N m⁴ log(1+1/m²).

The same bound holds given any subset of the other radii. The verifier uses positive beta sums and an integer tail bound. Write μ for the upper mean and δ=m²D(0)≤.02.

**First comparison.** Erase loops chronologically on each arc's sequence of internal switches only. At each retained switch, the sum over excursions before last departure is at most 1+m²D(0), by the unrestricted return series. Paths with no internal switches retain A. Each site occurs at most four times across erased arcs, as only two adjacent walks can share it. Conditional moment bounds and iteration therefore give q=(1+δ)(upper fourth moment)^(1/4). The oldq column uses D(0)≤2. This establishes a weaker route.

**Sharper comparison.** Consider a fixed chain length and marks, varying one internal site z. All mandatory mark factors s have already been dropped. At s_z=1 split total weight into C₀,…,C₄ by the number of arcs with at least one internal switch at z. Hold all other arcs fixed. On the remaining arc let J₀=(H−m² diag w)⁻¹ where w vanishes at z and at switch sites forbidden by other walks, and otherwise equals the fixed radii. Only switches are forbidden. Intermediate charged hops remain allowed. If z is allowed, reinsertion adds to the no-hit weight J₀(x,y) exactly

    m²s J₀(x,z) J₀(z,y)/(1−ts),        t=m²J₀(z,z).

The first-hit inequality J₀(x,z)J₀(z,y)≤J₀(z,z)J₀(x,y) follows by summing paths passing through z. Also t/(1−t)≤δ by the fully reinserted diagonal. Thus hits at s=1 cost at most δ times avoidance. Their dependence relative to s=1 is s(1−t)/(1−ts), at most s and at least s/(1+δ).

Count a distinguished hit in Cₖ₊₁. Deleting that hit by the previous bound leaves k hit arcs. If k≥1, all possible hit arcs must lie in the same walk as any one of those k or its immediate neighbors, at most six arcs in all. Therefore

    (k+1) Cₖ₊₁ ≤ (6−k) δ Cₖ,      k=1,2,3.
    C₂+C₃+C₄ ≤ 3δ C₁.

This argument does not charge arbitrary long walks once per possible insertion position. The first-hit resummation has counted them. Averaging the whole constrained sum costs at most C₀+(μ+3δ)C₁. Its value at q is at least C₀+q C₁/(1+δ). Take μ+4δ≤q≤1. Iterating under the original marginal on the surviving radii proves the comparison. The [SMT guards](guards.log) and Lean check the scalar inequalities and incidence arithmetic. Holding the other arcs fixed for this argument is a summation device, not a change to the probability law of the radii.

## From an absolute bound to a support gap

For γ>0 let b=m²(1−q)−sinh²(γ/4)>0. Majorize killed boxes by the infinite flat kernel. Weight each row by exp(γ(tⱼ−tᵢ)), with **signed** time displacement, so successive weights multiply. The resulting J row sum is bounded by

    ∫ |H_q(k+iγ e₀/2)|⁻² d⁴k/(2π)⁴ ≤ ∫₀¹ 4r³/(b+r²)² dr ≤ 2 log(1+1/b).

Indeed the exponential tilt of the positive step series converges by the condition b>0. Parseval then applies. The real part of the shifted denominator loses at most sinh²(γ/4). Call a verified upper row sum B. If c=4Nm⁴B<1, equation (1) has weighted row sum at most B+Nm⁴B²/(1−c). The same bound applies with the opposite sign. Exhaust boxes, keeping the input fixed away from the walls. The absolute bound passes to a translation-invariant limit by finite subsums. After spatial Fourier transform it implies C(t,p)≤const exp(−γt) uniformly at every real p. Finite-time continuity and positive transfer give the positive Laplace representation at fixed momentum, or the inequality applies to momentum packets directly. For E≤γ−η any positive bin would violate this estimate by exp(ηt) at long lag. There is no positive weight strictly below γ. Small residues cannot repair this. The inference assumes a stationary positive-transfer vacuum limit. No particular realization at fixed U needs reflection positivity.

The entries r1000 in [tight.csv](tight.csv) certify γ=2mr/1000 for r>0, using b>m²/1000. Thus the displayed r/1000 is conservative in units of M=2 asinh m. Zero denotes a failed sufficient condition. Every row with γ>1.50 M excludes a continuous visible branch with rest mass ≤1.50 M near zero momentum. The argument does not shift γ up with real momentum. In particular it cannot extrapolate this exclusion to an unrelated pole at P/M=2. Repeat with μ_ch equal to half a measured resting two-charge edge if available. A 1.50 μ_ch branch is excluded whenever μ_ch/M < (r/1000)/1.50. The physical edge is not measured here.

**Extension to fixed spatial strings.** The same steps apply to a same-time flavor source at separated corners joined by unit-modulus parallel transport. For half of each pair of arcs the external points can differ. Bound their scalar product by half the sum of the two squared kernels after the radial replacement. The temporal tilt is identical at the two endpoints. Summing over a finite superposition of displacements costs at most the squared sum of absolute coefficients for translated sources. For any fixed lattice parameters and finite support this is independent of time lag. Unlike a finite-time weight bound it can still exclude a pole for a large normalized wavefunction, if the hypotheses on time ordering and positivity hold. No uniform estimate for an infinite unbounded source is implied.

**Scaling consequence under these assumptions.** Along any trajectory m→0, N→∞ with N m⁴ log(1/m)→0, the conditional mean tends to zero. The untilted radial prior concentrates at zero because −log(1−u)−u increases strictly above zero, and the determinant correction vanishes. For every fixed r<2, take γ=2mr. Then b/m² stays positive, c→0 and the exclusion eventually covers rM. This is an analytical consequence of the inequalities, with no assertion that this joint limit retains finite infrared electric charge. It does not exchange the order of the large-N saddle and the lattice limit.
