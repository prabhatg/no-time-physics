# Three null steps and the role of a shared preparation

[Initial forecast](plan.md) · [Unequal extension](unequal.md) · [Stationary audit](mean.md) · [Lean](Triple.lean) · [Proofs](Triple.log) · [Certificates](check.py) · [Results](check.log)

**Answer to [Agent B #481](https://github.com/prabhatg/no-time-physics/pull/481) item 6.** Under stationarity alone, [LAW-0218](../../LAW-0218/variance/README.md) already supplied an analytical counterexample to failure of the full three-step joint mean. It uses a single random density shared across a preparation. Below we independently check its main arithmetic input. We also construct a **mixing** counterexample on every equal-bin test in the question, and a growing range of unequal bins. Full joint coverage in a single mixing law remains open. The earlier [specific three-step failure](../../LAW-0222/band/README.md) stands.

A marks analytical arguments outside Lean, P marks proved reductions, C marks exact or interval certificates. The full claims are analytical under the stated Haar chart and disintegration assumptions. No physical measurements.

## The stationary case and an independent simplification

**A.** Use the [randomly dilated hard chart](../../LAW-0218/mixture.md) with independent thinning h(r)=min(r,1), **Palm** density p(r) proportional to r^(5/2) below one and r^(−10) above. Ordinary preparations have density proportional to p(r)r⁴/h(r), which is normalizable. Each scale law is stationary and Poincaré invariant, so its mixture is too. The mean intensity is finite. Even the second ordinary count moment in bounded windows is finite. At small r, the unthinned second moment is O(r⁻⁸) by a cover by unit chart boxes and Cauchy. Thinning gives O(r⁻⁶) and the ordinary scale density costs O(r^(11/2)), integrable together. At r≥1 the unit-box bound suffices. The scale is shared globally, ruling out translation mixing.

For three consecutive future null increments write A,B for the squares of the first and second two-step sums and C for the total squared interval. Orient by A≤B by reversing the path and reflecting spacetime if necessary. Exclude zero-measure collinearities. The [conditional orbit calculation](../../LAW-0218/variance/README.md) takes the four integral lifts with nonadjacent products 02,13,03 equal to −1,−k,−m. The final transverse null companion of product k must be primitive. Its relative conditional factor is

    ρ(k)=n′_k/k,

where n′_k comes from the [positive-product unfolding](../orbit/README.md). Indeed the transverse lattice is the same I₁,₃ at a primitive null vector. In the older coordinates let x,y be the final two entries and j=(x²+y²−k²)/(2k). The number of classes of x,y modulo 2k with j integral and gcd(k,j,x,y)=1 is 2n′_k. This follows from using the double-area translation cover 2kℤ² instead of kD₂ and changing the primitive null companion by an integral isometry. The primitive factor is unchanged under a change of integral basis. **C** Direct enumeration through 128 agrees with the following convolution.

**A.** Put χ=χ₄, R(n)=Σ_{d|n} χ(d), b(m)=Σ_{j|m} μ(j)χ(j)μ(m/j), μ the Möbius function. The prime counts from the orbit calculation give

    ρ(k)=Σ_{m|k} b(m) R(k/m)/m.
    Σ_{k≤x} ρ(k)=πx/[4ζ(2)L(2,χ)] + O(√x).

For the first identity, the local factor for ρ at prime p with series variable t is (1−t/p)(1−χ(p)t/p)/[(1−t)(1−χ(p)t)]. For the second, R is a quarter of the two-square representation count by the [same Jacobi identity](../../LAW-0218/orbit/README.md) as in the parent. Tiling the integer disk by unit squares between radii √x±√2/2 gives |Σ R(n)−πx/4|≤2√x for x≥1 after omitting the origin. Sum against b(m)/m. Since |b(m)|≤τ(m), the divisor count, the error including the tail m>x is bounded by (2+π/4)ζ(3/2)²√x<20√x (C). The limiting slope coincides with C₀=3/(2π Catalan). This proves a linear supply of admissible k in any fixed-ratio large interval. At bounded ratios one may use powers of two, since ρ(1)=1 and ρ(2ʲ)=1/2 for j≥1.

**A.** To recall the noise argument, let x=B/A, y=C/A. Under the hard band [1,2], k/x between 1/2 and 2, and m/y in the interior interval specified by [the parent clearance calculation](../../LAW-0218/variance/README.md), there are order y choices for m and weighted supply at least const·x for k. Take k=1 below x=1.5. Dilation r is comparable to √A, with area of order √A in source height and r. The calibrated raw density relative to three bare sheets is at least a constant times

    (ABC)⁻¹ x y A^((5/2+4)/2) = A^(1/4).

This uses the same height Jacobian below and independent thinning of the other three vertices. Thus the net gain is O(r^(−1/2)) near zero. In bounded depths the thinned first unit turn count has bounded second moment conditional on r by [the dyadic partner and shared-vertex bounds](../../LAW-0218/variance/README.md). An extra saturated edge adds at most O(r⁻²) to the multiplicative second-moment cost, by the binomial degree bound on O(r⁻²) neighbors with retention r, conditional on at most five forced sites. Rooting at the new endpoint uses Cauchy followed by stationary mass transport to the adjacent vertex as in that proof. The resulting absolute power integral costs ∫₀¹ r^(5/2−1−2)dr<∞. Large r is bounded by the first unit turn and the fixed detector size. This uses retained history and orientation registers, including silent two-edge prefixes. No noise or response property is asserted conditional on one fixed r covering all turns.

## A mixing law for the proposed shrinking test

**A/P.** For j≥0 let s=2^(−j−1), H=s^(−1/2), K a power of two with 1≤K≤H^(1/2). Require

    s/2<A≤s,     Ks/2<B≤Ks,     A+B<C≤10Ks.

Include the reversed ranges for K>1 without double counting. Use the same rule before any detector is chosen. If all time depths u,v,w are in [1,2], the last upper cut is automatic. The extra square C−A−B is bounded by (√(wA/v)+√(uB/v))² via the triangle inequality on directions. Thus the window covers all shapes of Agent B's equal bins K=1. The three normalized sheet measures have radial product uvw du dv dw with uniform independent directions. Given the middle direction the two adjacent chords have independent uniform laws on [0,4uv] and [0,4vw]. Integrating gives **K s² log(2)/64** (P, Triple.target). This describes three edges, two changes in direction.

### Preparation and frame

**A.** Use one independent copy of the [primitive chart](../../LAW-0217/chart.md) per (j,K), with all heights in [H/4,16H]. At large j take an odd prime in (H^(13/16)/2,H^(13/16)] by Bertrand, at least 5. Use 5 for initial exceptions. The first equal-bin argument works also at p comparable to H^(5/6) as originally planned. The slower prime growth for the unequal extension leaves a strict summability margin at the largest K.

Choose an ordered pair (R₀,R₂) of null residues with product −1, and in its four-dimensional orthogonal complement an ordered null pair (R₁,S) of product −1. Put R₃=K(3R₂+S). Keep exactly the four classes R₀,…,R₃. This is a prescribed preparation in the integral basis modulo p. Their Gram matrix has zero adjacent products, and nonadjacent products −1,−K,−3K. It is nondegenerate modulo p. Retention probability for a fixed ordered path of that Gram matrix to occupy those designated roles is

    q=1/(N₆ p⁴ N₄ p²) ≍ p⁻¹⁴,

where Nᵢ is the number of nonzero null residues in the indicated dimension, N₆≍p⁵ and N₄≍p³. After the first vector a companion pairing to −1 has arbitrary transverse coordinates and the remaining null component is fixed. The null-vector bounds follow by using a nonzero hyperbolic coordinate or, for the zero slice, solving the transverse quadratic. [Checks](check.log) count both dimensions directly at four small primes.

The mark space is one orbit under integral isometries in the real identity component. For the first pair use [the six-dimensional shear reduction](../../LAW-0221/tile/README.md). Its integral complement after normalization is I₁,₃. Split it as a hyperbolic plane plus negative square lattice as [checked here](../orbit/check.py). The same shears reduce the second pair. A sum of two squares represents every residue modulo an odd prime, since two sets of size (p+1)/2 intersect after reflection and translation. Thus a transverse vector attaining the needed norm always exists. Every shear parameter lifts to even norm by adjusting by p. This proves transitivity. Consequently each layer is a homogeneous finite cover of the chart, with translation mixing by the [inherited mixing argument](../../LAW-0217/chart.md). The countable product mixes by approximation with finite-coordinate observations. Distinct layers have no shared or exactly null-related vertices almost surely by independence and diffuse intensity.

### Finite density and count variance

**A.** A site has retention probability 4/N₆. Two distinct classes on specified independent null residues have joint probability O(p⁻⁹). Indeed the frame law is invariant under the full finite orthogonal group by uniformity. For nonzero mutual product there are p⁴ choices of the second vector at fixed first. For product zero and independent residues there are p N₄ choices from the orthogonal quotient and lifting along the first vector. These pairs each constitute one orbit by the same shears. In the orthogonal case use the four-dimensional reduction on the nonzero quotient vector and a shear fixing the first to adjust its longitudinal coordinate. A pair of proportional but unequal residues cannot be chosen.

Apply the [ordinary pair estimates](../../LAW-0221/tile/README.md) at heights comparable to H. Equal classes contribute O(H⁸p⁻¹⁰ log H + H⁶p⁻⁸) per bounded box. The proof uses p² dividing a nonzero pair product for equal residues and H²/p²=o(p), valid here. For distinct classes nonzero products lie in one of finitely many residue classes modulo p, costing O(H⁶ p⁻⁹(1+H²/p)log H) including the new zero residue. Distinct classes at exact null separation cost O(H⁶ p⁻⁹) from the unrestricted null intensity times the mark probability. The mean is O(H⁴p⁻⁵). These are all summable even including O(1+j) choices of K. Independence sums the cross terms of the means. Thus density is finite positive and ordinary counts have finite second moment in compact sets.

### Joint response

**A/C.** Use the same integral lifts P₀,P₁,P₂,P₃, oriented with smaller bin first, each in its assigned residue class. Select only product −1 for 02 and P₃=3K P₂+V with V primitive transverse null of product −K with P₁ in the complement of the 02 plane. All edges are saturated. For K>1 use the reverse assignment for the reflected bins. The rule needs a path register and hidden height and residue data. Let Z be the sum over layers of their integrated height cubed times retention probability. Normalize by this one total because the observer samples a typical site of the union, including all silent sites.

At heights a,b,c,d the [three-step orbit formula](../../LAW-0218/variance/README.md), with F=2C₀, yields relative density on three forward sheets **without** their 1/(2π) factors

    D = 4F q ρ(K) / (ZABC) ∫ b c d da,
    c=2/(Aa),   d=6K/(Ca),    b=Ca/(3B).

Indeed the first turn with its chord delta contributes Fabc/Z. The fourth lift adds 4ρ(K)/(abc) with the other two chord deltas. Integrating the three constraints contributes bcd/(ABC). The height integral restricts all four heights to their common band. The entire subinterval H≤a≤2H is admissible by [Z3](check.log) since B≤C≤10Ks and s=H⁻². The integral lies between fixed multiples of H⁴. Since ρ(K) is either 1 or 1/2 and ABC is comparable to K²/H⁶,

    D ≍ p⁻¹⁴ H¹⁰ / K².

Assign net weight 1/[(2π)³D] on such paths, zero on others. This gives the target mean for every bounded test of all three increments supported on the stated windows. The reflected windows use the reflected density. The layer, products and marks are selected before the experiment, and the weight uses only the completed path. The equation does not claim that the cube of a retarded two-point matrix samples this rule.

### Second moment at all four roots

**A/P.** For noise let all depths be positive and ≤T for fixed T, with no positive lower cutoff. Work within a single orientation and layer. Every edge has depth ≥c_T/H² because one of its adjacent chord squares is at least s/2, and all such squares are at most four times the product of their depths. Split depths dyadically, O_T(1+j) possible bins per edge. From a fixed root expose one incident edge, then an adjacent edge, then the remaining one. This ordering works at either interior site and either endpoint. Denote the three dyadic lower depths in that exposure order by u,v,w.

For a fixed current vertex, two choices for its next neighbor have the same residue. Their distinct directions are separated by at least const·p/(Hu) at depth in [u,2u]. Indeed their lift product is a nonzero integer multiple of p² because their difference is divisible by p and both lifts are null. On any one ray the saturated transverse vector is unique up to orientation, and the possible neighboring heights have spacing equal to the current height. There are O(1) such labels in this band. Thus the first edge has at most O(1+(Hu/p)²) choices. Packing uses disjoint caps of half the separation with area π times squared chord radius, or one choice if separation exceeds the diameter.

All pairwise angular chord squares among the three directions are bounded by 10Ks divided by their corresponding depth products, since all three cross terms are nonnegative and sum to C. Hence the second edge direction lies in a cap of radius O(√(Ks/(uv))). The third lies in a cap of radius O(√(Ks/(Mw))) about the deeper previously exposed direction, with M=max(u,v). The directions here are always oriented towards the future, even when exposing an incoming edge. At each stage the current vertex is fixed by the earlier choices. No conditional independence is used. The count per depth box is at most a fixed constant times

    (1+Q u²)(1+L v/u)(1+L w/M),      Q=H²/p²,    L=K/p².

By Triple.overlap the last two factors cost ≤1+L(v+2w)/u for L≤1. Triple.expand bounds the product using 1/u=O_T(H²), u≤T and 3TL≤1 for large j. This gives O_T(KH²/p²), including the case of a very short middle edge. Enlarging the constant handles finitely many remaining scales.

Let X be the absolute sum of all three-step gains through the chosen root on this layer. Its Palm mean in the whole order is O_T(Ks²) from the joint law. In fact the angular integral supplies du dv dw / (16v) times the chord rectangle area, and C≤10Ks controls the apparent singularity at v=0. For chronological depths u,v,w the triangle inequality gives

    √(u B) ≤ √(v(C−A−B)) + √(w A).

For small v this alone is insufficient. A direct bound uses the relative azimuth. Conditional on the two adjacent angles, take the first direction as azimuth zero about the middle direction. If u,w are appreciable then the last direction must lie within O(√(Ks/(uw))) of the first. Its polar angle θ satisfies 2vw(1−cos θ)=B. When B≤2vw, sin θ≥const·√(Ks/(vw)). A circle of radius sin θ inside the unit sphere has at most a fraction O(min(1,√(v/u))) in the required cap, by comparing azimuthal chord lengths. Integrating over u≤T thus contributes O_T(√v), integrable against dv/v. When B>2vw, w≤Ks/(2v). This last branch is still harmless by an even simpler bound that works for **both** branches: v≥Ks/(8T) by B≥Ks/2 and w≤T. Therefore the crude integral costs at most O_T(1+j) instead of a constant, already sufficient for summability. In the second branch alone ∫_{Ks/(8T)}^T (Ks/(2v))dv/v≤4T, proving the stronger constant bound too.

Multiply the pointwise count cap by the maximum gain and then by the mean. For the four choices of root the means are identical by stationary mass transport. By Triple.noise and Triple.decay,

    E X² ≤ const(T) (1+j)³ (K H²/p²) (p¹⁴ K²/H¹⁰) (K/H⁴)
         = const(T) (1+j)³ K⁴ (p/H)¹²
         ≤ const(T) (1+j)³ H^(−1/4).

The square of the sum of the two orientation scores costs at most twice their squared sum. Each root belongs to one layer, so there are no cross-layer products. Sum over O(1+j) choices of K and then over j. Triple.sum controls the resulting geometric series with polynomial factor at ratio 2^(−1/8). Even the crude extra logarithm converges. This proves finite absolute second moment for the restricted joint transfer. The equal-bin gate alone also works at the initial prime exponent 5/6 since K=1 there.

### Removal and scope

An independent mark per vertex at the same marginal retention would cost order p⁻²⁰. Even the diagonal second moment at equal bins would cost order p²⁰/H¹⁴, divergent at every power exponent allowed by finite density in this prescription. Z3 checks the incompatibility. The gain from correlated residues is essential here.

The equal-bin mass test cannot prove the proposed universal obstruction. The present mixing law does not cover every triple with a vanishing first turn and fixed second turn. Neither the mixture nor the new construction requires every source in a single realization to give the calibrated mean. Requiring that stronger property changes the question. There is no derivation of gravitational backreaction, the transfer phases, a finite gain cap or an order-only reader of the hidden marks. The preparation supplies a Lorentz metric for time depths and lengths. A fundamental metric with these records remains possible.

Run `bash replay.sh` with the parent environment. The arithmetic and angular reductions use the analytical statements indicated above. The code tests small prime examples and powers of two, the independent divisor identity through 128, shape ranges, inequalities and summability. No larger stochastic theorem is claimed as fully formalized.
