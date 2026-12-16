# Independent orbit audit and a factor of two

[Forecast](plan.md) · [Intensity extension](radial.md) · [Lean](Orbit.lean) · [Exact checks](check.py) · [Results](check.log) · [Replay](replay.sh)

**Correction.** The ordered turning pair in [LAW-0216](../../LAW-0216/memory.md) has coefficient **C₂=1/(8V)**, half the stated value. Its weight A and the hybrid LLL weight must double. In [LAW-0217](../../LAW-0217/rare.md), **F=2C₀=1/(4πV)**. Both D₂ and D₃ must halve and both net weights must double. The third-step multiplier relative to the second stays unchanged. The original weights recover half the target in these two- and three-step constructions. The corrected weights recover the desired massless first moments. The conditional fourth-lift factor survives. The support exclusions, divergence of the absolute-transfer second moment and single-step and raw-count calibrations are unaffected.

## Where the factor enters

**Analytical reduction with proved Jacobian.** Use the same [hyperbolic chamber](../../LAW-0215/variance/chamber.md) of volume V for the integer Lorentz lattice, including spatial reflections. A pair of future null vectors with product one spans a unimodular hyperbolic plane. Its orthogonal complement is the negative square lattice. Equivalently, chamber reduction of the sum X of norm squared two gives (2,1,1,0). Indeed in the chamber with time t≥2, the spatial entries are each ≤t−1 with sum ≤t, so X²≥2t−2. At t=2 there are two ordered null splittings, exchanged by a spatial permutation. Fixing both vectors leaves eight isometries, as [exactly checked](check.log). The factor of two for ordering is already included by using eight rather than sixteen.

Unfold the sum over ordered pairs by tiling the quotient by their stabilizer. For a unit future observer with rest-frame time u the hyperbolic volume element after angular integration is 4π√(u²−1) du. Observed depth is τ=m u with m=√2. Division by 8V gives

    4π √(τ²−m²) dτ / (8V m²).

The comparison sheet δ₊(X²−2)d⁴X has radial marginal 2π√(τ²−2)dτ. Thus C₂=2/(8V m²). [Orbit.jacobian, stretch and fix](Orbit.lean) prove the rescaling and constant implications. A direct product of two null sheets at a timelike endpoint gives π/2 by evaluating the radial delta at half its rest depth. The conditional split is uniform by rotations, so the transverse joint density is F δ₊(U²)δ₊(W²)δ((U+W)²−2) with F=2C₂/π.

**Second derivation.** At one primitive future null U, unfold its stabilizer, as for C₀=1/(8πV). Pick a null integral companion pairing to one and use the negative square complement. All partners W of product one are this companion plus transverse z plus |z|²U/2. Integral z must have even norm. The stabilizing shears shift z by precisely that index-two lattice, since the transformed companion must be integral and an even-norm shift preserves the entire integral basis. Under the invariant conditional measure uniform translations modulo this lattice give d²z/2 after summing partners. Compact rotations, reduced by the finite integral group, preserve this measure. This equals d⁴W δ(W²)δ(U·W−1) by the unit-determinant hyperbolic splitting and the derivative two. Both vectors are future. Multiplying by the U sheet gives C₀ times the pairing delta, or 2C₀ times the sum-square delta, confirming F.

## Unfolding the entire ordered path at the initial site

**Analytical independent check.** Avoid conditioning on the first three sites. Use the [first-root coordinates](../../LAW-0217/chart.md) with height a at x₀=0. For the three later lifts with products 02,13,03 equal to −1,−1,−3 and neighboring products zero, n₁,n₂,n₃=0,−1,−3. The free integers can be taken to be v₁ null, v₂ of even norm, and w=3v₂−v₃ null with v₁·w=1. Indeed

    j₁=v₁·v₂,    j₂=v₂²/2,    j₃=3j₂−v₂·w.

[Orbit.unfoldGram](Orbit.lean) proves equivalence of the integer constraints given v₁²=0. Every lift has an integral unit pairing, hence is primitive. The full Gram determinant is one, so all adjacent planes are saturated. For two steps alone explicitly enforce primitivity of v₁ by saturation.

The transverse coordinates are U=Λv₁, Y=Λ(v₂−z), T=3Y−W with W=Λw. Summing over even-norm v₂ while averaging the original shear z gives d⁴Y/2 independently of Λ, by tiling with a fundamental domain of volume two. The remaining pair measure just derived gives **C₀/2** multiplying d⁴U d⁴Y d⁴T and three deltas of U², W², U·W−1. For the two-step calculation only U² remains.

Insert three height deltas of b−a U·Y, c−aY²/2 and d−a(Y·T−3Y²/2). Changing all six constraints to the three individual ambient squares and three pair products with their target values subtracted gives factor 2/a³ by the [exact determinant](check.py). Substitute U=b x₁, Y=c x₂, T=d x₃. This contributes (bcd)⁴. The ambient squares give (bcd)⁻² and the pair equations give 8/(bcd)². Together with the initial Palm factor a³/Z this leaves **8C₀/Z** times retention and the six chart deltas, restricting the three successive increments to the future. With only two steps the corresponding coefficient is **2C₀ abc/Z** by [Orbit.transfer](Orbit.lean).

Write A,B,C for squared chords 02,13,03. The three extra delta constraints fix c=2/(Aa), d=6/(Ca), b=Ca/(3B), contributing bcd/(ABC). This proves the stated D₃ formula with the corrected F, and independently recovers the same conditional fourth-lift factor 4/(abc) by dividing the two bare height coefficients. Under the hard band [1,2] at A=B=1, C=3 the allowed range is 1≤a≤2. Direct integration gives D₂=6F ln(2)/Z≈1.15621251, D₃=16F ln(2)/(3Z)≈1.02774446. These are local examples only. The hard band still has missing paths. [Arb](check.log) uses the historical V enclosure. [Orbit.renormalize](Orbit.lean) checks the ratio repair.

## Independent calibration by integer sphere counts

**Analytical with arithmetic checks.** Change the hyperbolic plane plus one negative axis to (+,−,−) by the [integral basis test](check.py). In diagonal signature (2,4), let N(R) count all primitive null points with common Euclidean radius of positive and negative blocks at most R. Unlike the Palm calculation this counts the original untransformed integer lattice.

First, N(R)/R⁴ tends to λπ³, with λ the chart density before height integration. For a Haar lattice the ambient mean is 2λδ(Q)d⁶x. Inside radius one its integral is λπ³ by polar integration. For a bounded chart box away from B=0, ambient scaling by R followed by (B,y,C)→(B/R,y,RC) gives the original height band and a spacetime box enlarged by R. Invariance and translation mixing imply the normalized count converges in probability to its mean. For integer-size boxes tile by unit boxes, use finite second moments and average covariances tending to zero with separation. Boundary strips are negligible in expectation. Approximate the radial region by finitely many such boxes, also using sign reversal for B<0. The omitted part can have arbitrarily small invariant measure since the origin, radial boundary and B=0 section have measure zero. Markov's inequality gives convergence in probability for the radial count.

For any ε>0, a fixed positive-probability neighborhood of the identity in the lattice quotient distorts Euclidean radii on the null cone by factors in [1−ε,1+ε]. This follows because the Euclidean six-norm is √2 times the common radius. For each sufficiently large R there exists a lattice in that neighborhood simultaneously close to the two limiting normalized counts at radii (1±ε)R. They bracket the identity-lattice count after restoring the respective powers of radius. Sending ε to zero gives the asserted deterministic limit.

Now [Jacobi's two- and four-square formulas, Thm. 3.15](https://www.few.vu.nl/~sdn249/modularforms16/NotesOld.pdf#page=45) give r₂(n)=4Σ_{d|n}χ₄(d), r₄(n)=8Σ_{d|n,4∤d}d. For s>2, sum primitive representations by squared radius n with weight n⁻ˢ. Removing common factors divides the series for r₂(n)r₄(n) by ζ(2s). Summing the two geometric divisor factors at each prime gives

    32 (1−4·2^(−2s)) ζ(s)ζ(s−1)L(s,χ₄)L(s−1,χ₄)
         / [L(2s−1,χ₄) ζ(2s)].

At two the local factor before primitive removal is (1+2·2⁻ˢ)/(1−2⁻ˢ). At odd primes the geometric identity in [the check](check.py) extends by continuity to character one. Multiply by s−2 and send s down to two. Partial summation gives 2λπ³ on the count side, since the cumulative count at n≤x is asymptotic to λπ³x². On the product side use L(1)=π/4, L(2)=Catalan and L(3)=π³/32 for χ₄. The limit is 32 Catalan/ζ(4). Thus **λ=16 Catalan/(π³ζ(4))≈.436709404069**, confirming [the prior normalization](../../LAW-0217/intensity.md) by a different route. At radius 256 the exact primitive count is 58,142,779,840 and the normalized estimate .43660259. No empirical length follows.

The six Lean theorems use Mathlib 4.19.0. Group disintegration, geometric identities before reduction, mixing, arithmetic theory and asymptotics remain analytical. The orbit and count laws use a background metric and allow a fundamental metric matching the records.
