# Does the charged logarithm or the scalar metric perturbation stop radial growth?

**The instability persists in a radial truncation.** Over the initial momentum shell κ=0.35±0.0003 and up to 50 hypothetical linear returns, the full map differs from the reference map by less than 0.000139 per return. The tested charged correction and scalar metric constraint fit well inside the [previous allowance](../../LAW-0267/instability.md) of 0.02. The original vacuum and arbitrary-state energy contradictions follow at 24 and 48 periods. A separately chosen cone shortens these sufficient upper limits to **19 and 37 periods**.

[Pre-score design](design.md) · [Exploratory extension](extension.md) · [Reference solver](reference.py) · [Arb enclosures](bridge.py) · [Log](bridge.log). Run `bash replay.sh`. Analytical comparison plus 144-bit Arb arithmetic. The ideal reference integrator is copied from LAW-0267. The phase change, gravity and integrated error bound below are new checks. This does not independently reproduce the ideal integrator.

## Background and the double zero

Adopt the [lighter fall potential](../../LAW-0266/fall/README.md) restricted to θ=0, positive radius, A⁴=1, and the uncut tapered chiral term. The radial projection is imposed. The full trace force can excite the other field. This truncation does not prove that θ remains zero or that this orbit is reached from inflation. Take one canonical Einstein scalar in spatially flat FLRW, no other stress or dissipation.

Let x=r/f, p=x⁴, z=x², s=mt and m=√32 G²/f. Write V for the potential in units G⁴. Write c=C/G⁴, d=D/G⁴, τ=c−2dζ, P=1+τ/2, χ=.00041351610496 S f/G⁴. Here χ denotes the chiral slope coefficient. With the parent adjusted q,

    V = P [1−qz−(1−q)z²]² + τ(p−1)/2
        − (c/2)p ln p − dζ(1−z)[2+ζ(1−z)] − χ x(1−z)²
      = (p−1)² D(p),
    D(p) = P + B(x) − (c/2) R(p),
    B(x) = P[(1−qz/(1+z))²−1] − [dζ(1+ζ)+χx]/(1+z)².

In this section D(p) is a function, distinct from the constant Higgs energy D. The factorization combines the portal and its matching term before taking a small difference. Define u=p−1. On the whole positive domain the divided differences are nonsingular,

    R=(p ln p−p+1)/u² = ∫₀¹(1−v)/(1+vu) dv,
    J=(ln p)/u = ∫₀¹ 1/(1+vu) dv.

For each cell bound the integrands using the hull of p and 1. Set y=u√D. Then

    dy/dp = [P+B+u Bₓ/(8x³)−cJ/4]/√D.

On .29≤p≤1.71 the log-free B and Bₓ magnitudes are below 10⁻²⁰ by direct interval jets, and |B+u Bₓ/(8x³)|<10⁻¹⁹. D differs from 1 by less than 3.56×10⁻⁷ and dy/dp is positive. Both edges have V>.5. This encloses all motion from the unique right turn at e=.5.

Primes now denote d/ds. Define e=16x′²+V, h=H/m=h₀√e and h₀=G²/(√3 M m). Then x″=−Vₓ/32−3hx′, h′=−(f/M)²x′²/2. Use a regular phase at the turns, y=√e cos α and x′=−√e sin α/4. The exact identities are

    e′=−6he sin²α,
    α′=p^(3/4) dy/dp − 3h sin α cos α.

Through s=450, Δe=.5−e lies in [0,1350h₀], and κ²=(k/(am))² drifts by at most 900h₀κ_initial². Compare to the fixed reference p₀=1+√.5 cos α and κ_initial on each return. Instead of independently interval-evaluating p and p₀ and subtracting them, use

    p−p₀=(p₀−1)[√((1−2Δe)/D(p))−1].

Start from the global D box, then re-evaluate D in the cell. The time-weight ratio ρ=(ds/dα)/p₀^(−3/4) follows from the exact angular rate. The certified upper period is below 7.875, so 50 returns complete before 450 if linear evolution persists. This closes the time bootstrap.

## Scalar metric constraint

Use the canonical single-field limit of [Kaiser, Mazenc and Sfakianakis, Eq. (20)](https://arxiv.org/abs/1210.8190) for the flat-slice scalar fluctuation Q. Use a fixed signed radial coordinate through zero-velocity turns. The smooth field equation needs no division by x′. For v=a^(3/2)Q, with constant normalizations absorbed, the canonical generator on (v,v′) has upper-right entry 1, lower-left −Ω² and zero diagonal. Explicitly

    Ω² = κ² + Vₓₓ/32 + Δg − 3h′/2 − 9h²/4,
    Δg = −(f/M)²[(3−h′/h²)x′²+2x′x″/h].

The Δg term comes from the scalar constraint, proportional in physical units to −a⁻³ M⁻² d(a³ ṙ²/H)/dt. Its size can be first order in H/m. The certificate uses |h′|/h²≤3, |x′|≤√.5/4 and |x″|<.266 from the background force. For the last bound use |Vₓ|/32≤.71 x³(P+c|ln p|)/4+10⁻¹⁸. Thus |Δg|<8.072×10⁻¹⁰. The field rescaling correction is below 2.71×10⁻²⁰. The quantity h in bridge.py is the fixed upper bound h₀.

With F(p)=√p (7p−3)/4, the curvature comparison is

    Vₓₓ/32−F(p₀) = F(p)−F(p₀)+(τ/2)F(p)
                     − c√p (16+12 ln p)/64 + [(p−1)² B]ₓₓ/32.

Enclose the first difference with F′ on the whole hull times p−p₀. Direct interval jets bound the last term below 10⁻¹⁸ in magnitude. This treats the charged coefficient c≈9.8315×10⁻⁷ explicitly throughout the cycle.

## Validating the growing direction

Let A₀ be the ideal generator at κ_initial and p₀, with Ω₀²=κ_initial²+F(p₀). In reference time ds₀=p₀^(−3/4)dα the true generator is ρA. The Euclidean logarithmic norm of A₀ is |1−Ω₀²|/2. The operator difference has norm max(|ρ−1|, |(ρ−1)Ω₀²+ρ(Ω²−Ω₀²)|). Integrate both upper bounds over the phase cells with ds₀, giving μ and ε respectively. The second half uses the same pointwise bounds by cosine reflection, with the drag sign and slow drift already enclosed. No reflection symmetry of the actual damped orbit is assumed.

Variation of constants bounds the full map difference by ε exp(μ+ε). The two propagators in the integrand occupy complementary portions of a return, so μ enters once. At 512 cells per half, μ<3.573 and ε<3.879×10⁻⁶. This gives the 0.000139 bound. Even the 128-cell run gives less than 0.000147. The [previous reference transfer](../../LAW-0267/band.py) supplies a common strictly positive entry floor. Each corrected map takes (1,4) to at least 2.3 times itself. An additional integrated operator perturbation of .0004 per cycle, at fixed background and endpoint hypotheses, would still keep the map error below .0144.

For the exploratory vector (1,4.5) the component ratios exceed 2.6091 and 2.6209 without the extra stress. Use 2.60. Products retain this lower growth for any sequence of allowed maps. At the outer turns Ω² lies between 3.045 and 3.047. Thus converting the two outer endpoints to oscillator units costs at most a factor 2 in singular gain. For canonical modes with the positive instantaneous excitation budget of [LAW-0267](../../LAW-0267/instability.md), let S≥2.60ⁿ/2 be this gain. The vacuum exit excitation is at least S²/4−1/2. Arbitrary input and output excitations sum to at least S/2−1 from the cross-time commutator. The shell dilution is bounded by exp(−1350h₀)>.999. Integration gives lower estimates of 1.561 G⁴ after 19 cycles for vacuum input and 2.401 G⁴ summed across both ends after 37 for arbitrary states. These violate the assumed G⁴ per endpoint.

The endpoint budget concerns the canonical oscillator, with instantaneous zero point removed. It is a consistency criterion, not a unique gauge-independent local energy of interacting gravitational perturbations. A failure of linear evolution need not release heat. Interactions, nonlocal effective action corrections, other fields, state changes or a different interpretation of the quadratic budget remain outside the proof. The return count does not provide seconds without m. Momentum-shell labels require spatial calibration independently. An identical-record fundamental metric remains allowed.

## First instability band, including both edges

[Agent B follow-up design](edges.md) · [Edge solver](edges.py) · [Brackets](edges.log) · [Lean reductions](Edges.lean) · [Lean log](Edges.log). Run the full `bash replay.sh` with Lean and MATHLIB_ROOT as for the parent. The partial `bash replay.sh --skip-lean` checks the saved proof log. The reference solver now exposes both the half and full transfer.

These edges are for an exactly periodic, **frozen** oscillator at e=.5. There is no Hubble friction, no redshift and no scalar metric perturbation in the definition of that periodic problem. In the expanding model the directly controlled quantity is instead the product on the finite shell above.

| Frozen radial potential | Lower edge in κ | Upper edge in κ |
|---|---:|---:|
| Leading | 0 exactly | (.5447250957041, .5447250959278) |
| Including matched charged logarithm, portal and chiral term | 0 exactly | (.544720, .544730) |

The leading upper momentum is approximately 4934.83931 GeV in the inherited calibration. Exponential instability holds throughout the open interval. The two edges have trace 2, which still allows secular growth. The enclosures do not resolve the sign of the shift in the upper momentum.

Write the frozen outer-to-inner map with rows (a,b),(c,d). Time reversal gives the full trace 2+4bc, with ad−bc=1. The Arb calculation encloses a<−2.10, d<−.266 on 28 adjacent κ intervals covering [0,.56] for the leading orbit. At zero momentum the derivative of the background with respect to time is a Jacobi solution that vanishes at both turns. Its initial derivative is nonzero, so b=0 exactly. Direct intervals give c<0 at zero. In the matched potential, the full phase comparison above can instead stop after the first half, with drift and metric terms set to zero. The wider enclosures still apply because the drift intervals and symmetric perturbation boxes include zero. For the enlarged κ interval [0,.56] the half-map error is below .000020. This preserves the signs of both diagonals and c at zero. Direct bounds in [the charged log](bridge.log) also give c<0 at .544720 and c>0 at .544730.

**Why the scan cannot miss an intervening window.** Let λ=κ², and fix either fundamental column y with initial vector (1,0) or (0,1). In one given frozen background the half-period is independent of λ. For λ₁<λ₂ the Wronskian W=y₁y₂′−y₁′y₂ starts at zero. The two equations give W′=−(λ₂−λ₁)y₁y₂. Thus the final W equals −(λ₂−λ₁) times the overlap integral of the two columns. For equal parameters the overlap is strictly positive because neither solution vanishes identically. Continuous dependence on λ and compactness give one positive separation threshold below which the overlap stays positive across the whole interval, simultaneously for both columns. No sign assumption on the individual solutions is needed.

For the first column this strict negative W implies c₂/a₂<c₁/a₁. For the second it implies b₁/d₁<b₂/d₂. Subdivide any interval in λ into sufficiently short steps to obtain both strict monotonicities globally. Hence b<0 for all κ>0 up to .56, while c changes sign exactly once, at the root bracketed by the signed tests. Before the root bc>0 gives trace above 2. After it bc<0 and ad>0 give trace strictly between −2 and 2. The leading bracket uses 28 sign-certified bisections after the global sign proof. This excludes missed gaps between sampled frequencies.

Lean checks the product-rule algebra given the two equations, the strict ratio comparisons given the integrated Wronskian and positive overlap, and the uniform-step chaining argument. Integration, continuous dependence, reflection, the time-translation mode, and the intermediate-value theorem are analytical steps. The point and interval transports are Arb checks. They do not certify a full two-field band or determine nonlinear saturation.
