# Concentration challenge for the thinned order

[Initial forecast](plan.md) · [Two-step extension](follow.md) · [Lean](Cusp.lean) · [Z3 and exact powers](checks.log) · [Replay](replay.sh)

**Independent mathematical audit.** The primary thinning passes both proposed second-moment tests, yet its two-hop response has infinite variance. The revised thinning passes the new test. Even at a single fixed spacing the ordinary count has infinite third moment from extreme boosts. Within the straight-chain construction the sharp common moment threshold for counts, absolute one-step row mass and the two-step signal is (4+√7)/3 ≈ 2.21525. The threshold uses analytical inequalities with Lean algebra. These are properties of the assumed ensemble with a background metric, external spacing and hidden preparation.

## Ordinary windows and extreme boosts

Write p for the spacing density at a typical retained event, h for retention at each lattice site, and λ=h/r⁴ for conditional intensity. The ordinary spacing density is p/(Zλ), Z=∫p/λ. In the primary law p=252r²/(1+r)^10, h=r²/(1+r²), and 1/Z=5/7 by beta integration. The first scratch assertion 5/4 failed. The exact moments E_p r²=2/5, E_p r⁴=1 give the corrected value. Counts refer to all retained sites in an ordinary bounded window W of positive four-volume. Include W in a Euclidean ball of radius T in the supplied laboratory frame.

**Analytical bounds with Z3 geometry.** In the [orientation chamber](../../LAW-0215/variance/chamber.md), let u=(u₀,s,y,z) be the time row of the Lorentz map L. At s≥1, 0≤z≤y, s+y+z≤u₀=√(1+s²+y²+z²). Thus y+z≤1/(2s), u₀−s≤1/s. The rectangle y∈[1/(16s),1/(8s)], z∈[0,1/(16s)] lies in the chamber. The measure ds dy dz/u₀ therefore has marginal comparable to ds/s³. [Z3](checks.py) uses S=1/s², Y=sy, Z=sz and D=s(u₀−s) for these inequalities.

A translated lattice coordinate ξ whose image rLξ lies in the ball satisfies |v·ξ|≤(T/r)‖Lv‖₂ for any v, by the Minkowski inner product and Euclidean Cauchy. Put R=T/r. For v=(1,±1,0,0) the two norms are √2(u₀∓s), and for the two transverse axes they are √(1+2y²), √(1+2z²). Counting the translated integer values of the four independent linear forms gives

    N_full ≤ C (1+R)² (1+R/s) (1+Rs).

On s≤1 use C(1+R)⁴. For q≥1, conditional on r and orientation, E N_full=vol(W)/r⁴. Bound the remaining power q−1 by the displayed supremum. Integration over boosts is finite for q<3. Independent thinning gives E[N^q | N_full] ≤ C_q [h N_full+(h N_full)^q] for 1≤q≤3. Indeed the binomial third moment is at most μ+3μ²+μ³ with μ=h N_full. Use N^q≤N³ for μ≤1 and Jensen on N³ for μ≥1. For r≤1 the resulting conditional bound after orientation averaging is C_W(λ+λ^q), since the supremum is at most C_W r⁻⁴(1+s). For r≥1 it is C_W λ. Jensen supplies a matching lower bound (vol(W) λ)^q. Thus for 1≤q<3 ordinary count finiteness is equivalent to ∫₀¹ p λ^(q−1) dr finite.

**At q=3 a second obstruction applies.** For fixed r,s a nonempty window requires that the translated integer coordinate ξ₀−ξ₁ lies within √2 R/s of the center projection. Its fractional part is uniform. This event has probability ≤2√2 R/s. Conditional mean retained count m=vol(W)λ is independent of orientation for stationary homogeneous thinning with orientation-independent marginal. The same support bound holds with correlated removals. [Cusp.conditional](Cusp.lean) integrates the cubic tangent on the supporting event and gives E[N³ | r,orientation]≥m³ s²/(8R²). Multiplying by the lower chamber density gives a logarithmic divergence, with [Cusp.logLoss](Cusp.lean) proving the integral lower bound on finite cuts. This argument does not condition on observing a lattice site. It excludes a finite ordinary third moment even if a lower cutoff removes every small spacing.

## The first row and two-hop noise

Take p comparable to r^α and h comparable to r^γ at zero, with the proposed decaying tails. A detector patch intersects the causal cone away from the origin with positive sheet volume. At fixed r the mean number of candidate unit timelike directions is comparable to r⁻² by [orbit unfolding](../../LAW-0215/variance/chamber.md). The uniform upper bound is O(r⁻²) by hyperbolic packing. After thinning conditional on the top, the weight magnitude on the first branch is comparable to r³/(ph) because f(0)>0. Fixed gating probabilities only change constants. Thus for γ≤2 the q-th absolute one-row moment integrand near zero is comparable to

    B = p (r/p)^q.

Jensen after taking the mean gives the lower bound. The binomial estimate for retained directions gives the upper. The null component with weights O(r²/h) has bounded conditional moments for these exponents. Large r causes no timelike problem on compact patches and the specified null weights are bounded there or have integrable moments. These statements concern the one-hop branch with the frozen shell law. Labels matter. A timelike 2e₀ interval retaining the center while losing its six null intermediates becomes a three-point chain. The original chain criterion no longer recognizes primitive null directions.

**Repeated chain.** On the m=2 branch, at the top of a straight unit timelike chain the expected number of completed paths in the patch is comparable to h²/r². The two lower sites have fixed color probabilities. The continuum K*K is strictly positive just inside the light cone for nonzero second mass moment. Indeed the convolution of two future null sheets is π/2 in the interior by rest-frame radial integration, and smooth corrections vanish at the boundary. The absolute product per chain is therefore comparable to r³/(p h²) from the dilation of the endpoint shell. Choose a nonnegative compact detector positive on a smaller patch and supported near the cone. For small enough r the straight-chain products have the same sign. Conditional expectation over the prepared signs removes mixed turns. Jensen then bounds the q-th absolute output moment below by the sum of the q-th powers of individual straight-chain contributions. This gives the necessary integrand

    C = p (h²/r²) [r³/(p h²)]^q.

For the primary design the q=2 integrand is comparable to r⁻², so the second moment diverges despite finite absolute mean. For γ≥1 this lower bound also has the correct order on the m=2 branch. To bound all mixed turns, count tuples of up to three two-hop paths by exposing their supporting complete chains from known vertices. The first chain has expected multiplicity O(h²/r²). Each successive supporting chain meeting the known set only at its anchor has at most O(r⁻²) choices and requires two fresh retained sites. If it meets a second known site, the direction is fixed up to finitely many position choices. All vertices lie in an enlarged bounded window because any supporting edge in the original path has bounded time depth. This gives an O(h²/r²) bound for each integer raw moment through degree three of active path count. Noninteger powers between one and three are bounded by the cube. Multiply by the common product bound. A single activated edge on this branch has smaller small-r exponent cost when the product grows.

| Design | Finite ordinary count powers | First branch absolute row | Repeated branch two-hop signal | q=2 integrand exponents in order |
|---|---:|---:|---:|---:|
| α=2, γ=2 | q<5/2 | q<3 | q<5/3 | 0, 0, −2 |
| α=5/2, γ=1 | q<13/6 | q<7/3 | q<7/3 | −1/2, −1/2, −1/2 |

Thresholds are strict. The table treats the named branches separately, with the prescribed mark correlations. It does not certify the sum over arbitrarily many branches.

## Exploratory sharp common threshold

In this same straight-chain scheme require all three costs finite at 2≤q<3. For arbitrary positive p,h the lower bounds require integrability of A=p(h/r⁴)^(q−1), B and C above. The Jensen lower bound for B still applies for any γ. Hölder with weights a=(q−1)/q, b=(3−q)/(2q), c=a/2 gives integrability of A^a B^b C^c. Both p and h cancel, leaving r^E with

    E+1 = −(3q²−8q+3)/q.

[Cusp.exponents and threshold](Cusp.lean) prove the weight, cancellation and sign calculations. At and above q*=(4+√7)/3 this is nonintegrable, even with logarithmic adjustments. The bound is sharp for the three tested costs. Set α=√7, γ=1 with the same large-r behavior as the revision, for instance p proportional to r^α/(1+r)^(α+8). The integrand exponents become α−3(q−1), α−q(α−1), α−q(α−1). All exceed −1 when q<q*. This choice changes the preparation after the score. The [solver](checks.py) separately checks powers 11/5 and 20/9 and excludes simultaneous count and repeat variance at γ≥2. This is a constraint on the marked construction. It supplies no universal bound for all possible Lorentz-invariant orders.
