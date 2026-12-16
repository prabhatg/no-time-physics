# How many small turns can one fixed order afford?

[Plan](plan.md) · [Lean](Cost.lean) · [Proof log](Cost.log) · [Exact and interval checks](check.py) · [Results](check.log) · [Replay](replay.sh)

**Decision.** The product-orbit proposal survives. In the independent height class, a necessary ceiling of 79 length doublings [previously](../../LAW-0222/band/README.md) becomes **21**. It becomes **16** when the full joint distribution must also pass a positive inverse-chord probe. These conclusions require both a unit ceiling on the second moment of absolute transfer and an identification of one length doubling with two squared-chord octaves. Neither follows from the event law. The argument concerns paths through actual events. It gives no observed gravity edge.

A denotes an analytical reduction outside Lean. P means proved in Lean for the specified reduction. C means a certified exact, interval or Z3 result. There are no simulated or measured trials.

## The common geometry and first moment

**A.** Use the [primitive chart](../../LAW-0217/chart.md) and [LAW-0219 transfer gate](../../LAW-0219/order.md) with a single Haar lattice, independent retention w(a) in [0,1], Z=∫a³w(a)da positive and finite, W=∫a w(a)da, heights positive. At a typical retained middle event the height density is b³w(b)/Z. Incoming and outgoing null increments are future vectors X=mΛU/a and Y=lΛV/c. Here a,c are outer heights, m,l positive integers, U,V primitive future null vectors of the integral (+−−−) lattice, and Λ the shared random Lorentz transformation. The incoming lift has the opposite transverse sign. Use both depths in [1,2]. Exclude collinear directions. Put d=U·V≥1, A=(X+Y)²=2dml/(ac)>0. All these depths and the chord scale use a supplied flat background.

For fixed m,l,U,V, the shear phases against U,V are jointly uniform modulo one because the integral rows are linearly independent. Use the [parent shear cover](../../LAW-0217/chart.md) to integrate longitudinal labels. The allowed longitudinal coordinates on each lift are coprime to its transverse multiplier. Averaging over one period of m and one of l therefore gives

    [φ(m)/m][φ(l)/l] w(a)w(c) da dc / b².

The periods are independent even when the two rows do not span a saturated sublattice, by surjectivity of the rank-two real map on tori. Averaging over b leaves W/Z. Stationary mass transport gives the same path intensity at either outer root. This statement uses translation once per path. It makes no claim about independence of paths.

## Unfolding the full positive product

**A with P/C steps.** Use the [LAW-0218 second derivation](../../LAW-0218/orbit/README.md) for one primitive U. Write δ₊(U²)d⁴U for the future null sheet. Its coefficient is C₀=3/(2π Catalan) from [LAW-0219](../../LAW-0219/ratio/README.md). First allow **all** future integral null V with U·V=d. In an integral basis consisting of U, its null companion E, and a negative square complement, the partner must be

    V = dE + z + jU,       z ∈ ℤ²,       2dj=|z|².

The basis exists for one U by the determinant-one matrix in [check.py](check.py) in absolute determinant, and for every U by [integral chamber reduction](../../LAW-0215/variance/chamber.md). Integer shears of the stabilizer translate z by dD₂, where D₂ consists of pairs with even norm. In fact translation vector h must be integral and |h|²/2 integral by the image of E. The matrix T in the check proves the converse and preserves the bilinear form. A transverse rotation or reflection preserves area. The full stabilizer average can use the translation cover and compact angular average, since changing the integral angular representative permutes all the admissible residue classes.

Put z=(r+s,r−s). These coordinates parametrize D₂ bijectively and have area factor 2. The condition reduces to d dividing r²+s². A shift by d in either coordinate preserves admissibility (P, Cost.shear). Write n_d for the number of solutions modulo d in these coordinates. Uniform translation and summation over the allowed classes then give transverse density n_d/(2d²) per d²z. In the comparison invariant measure

    δ₊(V²) δ(U·V−d) d⁴V = d²z/(2d)

because the V² derivative in the U direction is 2d. There is no negative-energy branch at d>0. The raw coefficient relative to the product of the two sheets and pairing delta is therefore C₀ n_d/d. At d=1 this yields 2C₀ relative to the sum-square delta, retaining the historical factor-of-two correction.

Restrict V to primitive vectors by replacing n_d with n′_d. A partner V=kV₀ with V₀ primitive has k dividing d. Dilation of its shell costs k⁻² and the pairing delta returns k. Thus n_d=Σ_{e|d} n′_e. Equivalently in each primitive test take gcd(d,r+s,r−s,(r²+s²)/d)=1. This test includes the longitudinal coordinate j and the parity of the complement. **C** Two direct torus enumerations through d=128 agree with each other, the divisor relation and the Euler factors. In particular n′₃=0 despite n₃=1. The parity check uses bit vectors because parity depends only on the low bit. An initial unbounded nonlinear modular Z3 query was interrupted without a verdict. Cost.lift checks the underlying scaling of the divisibility test.

## Euler factors and orbit budget

**A/C.** By Chinese remaindering n_d is multiplicative. For odd p≡1 mod 4 a square root of −1 exists modulo p by cyclicity and lifts one digit at a time since twice the root is invertible. A linear change reduces the congruence to xy=0 mod pᵉ. Each valuation of x from 0 to e−1 supplies (p−1)p^(e−1) pairs and x=0 supplies pᵉ. For p≡3 mod 4 both entries must be divisible by p^ceil(e/2) by division by the common power of p and impossibility of a square root of −1. At two the solution requires equal parity, so r=x+y,s=x−y gives a two-to-one map from pairs modulo 2ᵉ onto the equal-parity pairs. Dividing the norm by two reduces the exponent by one and lifts with multiplicity four, hence n_{2ᵉ}=2ᵉ.

For t=1/p and χ=χ₄(p), the local sum of n_{pᵉ}/p^(3e) is (1−χt³)/[(1−t²)(1−χt²)] by exact geometric summation in [check.py](check.py). Therefore

    D = Σ n_d/d³ = ζ(2) L(2,χ₄)/L(3,χ₄),       (π² C₀/2) D = 4.
    Σ n′_d/d³ = D/ζ(3),       Σ φ(m)/m⁴ = ζ(3)/ζ(4).

Use L(2,χ₄)=Catalan, L(3,χ₄)=π³/32 as in [LAW-0217](../../LAW-0217/intensity.md), and Σ_{k|m}φ(k)=m by grouping residues by gcd. All positive summations permit Tonelli exchange.

**A/P.** After changing the sheets to X,Y, the density factors are (a/m)²(c/l)². The pairing delta contributes 2ml/(ac) times δ(A−2dml/(ac)). The two bare null sheets in depth and A have measure π² du dv dA on 0<A<4uv, by uniform cosine. For the upper bound drop that last angular restriction after integrating the A delta. For any subset of positive turns, divide by A². Cost.factor proves the simplification

    (a/m)²(c/l)² · [2ml/(ac)] · n′_d/d · [φ(m)/m][φ(l)/l] / A²
      = (a³c³/2) · (n′_d/d³) · [φ(m)/m⁴][φ(l)/l⁴].

Let Q(s)=E Σ_{0<A≤s} 1/A² per typical site with the specified depths. The same ceiling holds for all positive A. Integrating the depth rectangle of area one and both heights gives

    Q(s) ≤ (π²C₀/2)(W/Z) Z² (D/ζ(3)) [ζ(3)/ζ(4)]²
          = B W Z ≤ B Z^(3/2) = C,        B=4ζ(3)/ζ(4)².

Dropping the two longitudinal coprimality tests replaces B by 4ζ(3). This reproduces the proposed raw budget 49.77662337 at Z=19/4. Retaining them gives C≈42.49242044. These are upper bounds on the budget. They need not be attained.

## The cost of rare large heights

**A/P.** Take T²=2/s and y²=∫₀ᵀ a³w(a)da/Z. Every admissible pair has ac≥T² and so at least one outer height is ≥T (Cost.corner). Excluding the low-low square replaces Z² above by at most (1−y⁴)Z². The low part of W is at most y√Z. Cost.filled proves this by comparison to a filled interval [0,R] with R⁴/4=y²Z, integrating (R²a−a³)w(a) separately below and above R. Zero cubic mass gives zero low part by nonnegativity. Increasing T also gives W≤√Z. The high part of W is at most (1−y²)Z/T². Therefore

    Q(s) ≤ C [4/5^(5/4) + √Z s/2].

Cost.extremum and Cost.split prove the sharp maximum of y(1−y⁴) and the displayed relaxation. The two bounds can be combined by taking the smaller. This step uses the same profile at the middle and the two outer events. It need not hold with different species-specific populations.

## Power and exposure gates

**A/P/C.** Put s_j=2^(−j−1), j=0,…,n−1. On (s_j/2,s_j] the target mass of the two sheets normalized by (2π)⁻² is s_j/8. Require at least .99 times this absolute mean through actual paths in every bin. Let V be the sum of absolute weights on all these paths on a draw. For integer k with 0≤k<n let Y be the maximum 1/A over paths in the last n−k bins or zero when absent. Then E Y²≤Q(s_k). The bin requirement implies E[VY]≥.99(n−k)/8 since 1/A≥1/s_j in each bin.

A **separate stronger requirement** is to reproduce the full positive probe 1/A within 1% on every bin. Then E[VY]≥.99(n−k) log(2)/4, with integral proved by Cost.probe. In either case Cost.noise integrates a square completion. Write α=.99/8 or .99 log(2)/4 respectively. Then

    E V² ≥ α²(n−k)² / Q(s_k).

If the denominator vanishes there is no coverage. The lower bound tolerates cancellation and dependence among paths. For the bin gate with unit cap, k=4 gives n≤43. With the additional inverse-chord test k=3 gives n≤32. Under n=2m this means m≤21 and m≤16 respectively. One should not compare n directly to m. At the finest s=2⁻ⁿ the expected number of admissible paths in that bin is ≤s²Q(s). Thus a path gain ceiling must be at least .99/(8sQ(s)) and a .95 chance of a hit requires at least .95/(s²Q(s)) attempts with these marginals. Independence between attempts is unnecessary for this union bound.

| m | Bin power floor | Full power floor | Gain floor | Attempts floor |
|---:|---:|---:|---:|---:|
|43|4.2585|7.9114|4.21×10²³|2.50×10⁵⁰|
|57|7.6633|14.1496|1.13×10³²|1.80×10⁶⁷|
|84|17.0340|31.2657|2.03×10⁴⁸|5.84×10⁹⁹|
|202|101.3331|184.6669|2.24×10¹¹⁹|7.13×10²⁴¹|

Rounded down at fixed Z=19/4. Z3 excludes the two next n values and all above using conservative rational bounds from Arb. The tests concern two steps and do not require a new three-step argument.

## Density rather than power

[Exploratory extension](density.md). **A/C.** Keep unit power and allow the entire height profile to change. A necessary condition is

    α²(n−k)² ≤ B Z^(3/2) [4/5^(5/4)+√Z / 2^(k+2)].

The right side increases with √Z. Arb bisection supplies lower bounds on the physical-chart intensity λZ, using λ from [the parent calculation](../../LAW-0218/orbit/README.md), with the strongest cutoff k among 0 through 15 retained. For m=43,57,84,202 the bin-only floors are 5.4032, 8.0317, 13.7741, 45.9134 events per chart four-volume, compared with the original 2.07437. The full-probe floors are 8.3179, 12.3573, 21.2233, 70.8974.

As n grows this requires Z=Ω(n^(4/3)). More precisely liminf Z/n^(4/3)≥[α²/(B·4/5^(5/4))]^(2/3). On any subsequence with bounded normalized Z take k=ceil(log₂ n), so √Z/2ᵏ tends to zero and k/n tends to zero. This proves the necessary scaling without extrapolating a finite data fit. No matching sufficiency or universal optimal cutoff is claimed.

**Removals.** The marked correlations of LAW-0221 violate independent height retention. An off-site response or a detector measuring endpoints only need not reproduce path-bin masses. Without unit power no instrument threshold is selected. Neither transfer power nor density in arbitrary chart units fixes an Einstein coefficient or predicts a departure in metres. Duration and spatial distance in this module both use the supplied metric. A fundamental metric generating the same records is allowed.
