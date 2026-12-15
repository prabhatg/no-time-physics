# How many spatial links must a charged detector read?

**Certified inequalities under the reductions below.** At the conducting wall of the compact face disk, any spatial charged source with a normalized two-step reading ≥.01 must read at least **(R−1)²/40860 fine links** in the worst case. This includes classical adaptive algorithms, discontinuous phases, arbitrary signed Fourier content and postselection. A second obstruction applies even with unlimited link access. **Any** integer string times a product of unit phases, each depending only on a single spatial plaquette, loses every bounded-energy overlap as R grows. This includes a natural attempt at a compact Coulomb phase.

A rival with the same bulk plaquette means but bounded independent link noise evades both the conditional mixing argument and the earlier path-sum obstruction. It admits a unit-norm compact phase with static reading above 1/2 and read count O(R² log² R). This is a static control outside the disk. The bulk isolated electric upper edge in the actual model remains open.

[Design](plan.md) · [Tube](extension.md) · [Branch](principal.md) · [Real rotation](late.md) · [Adaptive challenge](adaptive.md) · [Product test](product.md) · [Lean](Probe.lean) · [SMT](guards.py) · [Exact control](check.py)

## Shared setup

Retain the [LAW-0197 box and walk bounds](../../LAW-0197/compact/README.md) and [LAW-0198 probes](../../LAW-0198/compact/README.md). The corner matter fields are 256 replicas of two complex flavors with precision H, diagonal before hopping d=1.51, switches below .01, face transport K and Wilson coefficient ≤17 on fine squares. Both bulk calibrations 15/16 and 31/32 are covered. Fix tangent links on the wall of the spatial cube of fine radius L=2R. Use coarse time separation T≥2, a positive stationary transfer and the prescribed time and length units. Counts supply neither unit. A fundamental metric remains possible.

For a gauge-covariant spatial dressing D of unit charge relative to that wall put Z=E|D|²>0. Write C(T) for the two-point function with conjugate dressings at 0,T and a matter component at the origin on each slice. Thus C(0)≥Z/d. The static reading A uses the straight temporal transporter instead of the matter pair, normalized by Z. Its phase avoids the selected spatial links. The bounds below apply directly to both readings. No positivity of Fourier coefficients and no static-to-matter conversion are required. By positive transfer, weight at energies ≤E is bounded by exp(2E) C(2)/C(0). All limits remove the wall before taking large time.

### A conditional matter estimate for both tests

**Analytical reduction.** Restore the complex Gaussian fields before conditioning. At fixed matter, auxiliary variables and other links, link dependence of the log weight is a sum of Wilson cosines and directed K route terms. Write Bₑ for the sum over occurrences of fine edge e in those routes of their nonnegative transport weights times (|φ_start|²+|φ_end|²)/2, summed over replicas and flavors. This bounds the sum of absolute terms touching e. An occurrence is counted even if its phase later cancels. Each route has at most eight steps and spatial sup-radius range at most two.

We use Y=Σ aₑ Bₑ with deterministic nonnegative weights, in groups indexed by distinct coarse shell radii r. Each group has total weight ≤4. Its fine edges touch the shell or a square containing an edge crossing from radius 2r to 2r+1. Put M=Σ aₑ. Conditional on **all links and disk auxiliaries** in the original unshifted law,

    E exp(Y/200) ≤ exp(380 M/200).

Here is the reduction behind the constants. The diagonal quadratic weight of one edge per replica and flavor has total mass ≤2·5/27 by the parity enumeration of outgoing and returning halves. The flat maximal-switch inverse dominates every absolute G=H⁻¹ entry, with diagonal ≤1. Hence the trace after covariance weighting is <190M. For the operator norm use the row sum of the absolute covariance times the diagonal weights in one replica. For each relevant e choose the outward axis and sign of a neighboring crossing. Every contributing coarse endpoint has this signed coordinate in r−1 through r+2, since a route lies within one two-fine-step face box. Use the flat product-walk bound summed over target flavors. For a fixed walk length retain this axial probability and bound the others by pⱼ(0)³ for the (1,4,1)/6 walk. For each sign, axis and offset, the axial probabilities sum over r to at most one. Allowing weight four at each r gives the bound

    4·(10/27)·6·4·(2/3) Σ pⱼ(0)³ ≤ 4·(10/27)·6·4·17/12 < 100.

We use the inherited pⱼ(0)²≤1/(2j) for j≥1. The covariance-weighted Hermitian matrix has the same nonzero spectrum as the product used in the row bound. Each independent complex Gaussian eigenmode contributes (1−λ/200)⁻¹. Apply −log(1−x)≤2x for x≤1/2 to obtain the estimate. It is uniform in the conditional links, including weights selected from those links before integrating the matter. The product of the two matter insertions has conditional absolute second moment ≤2 by Wick contraction and first absolute moment ≤1.

## 1. Query budget

Select the first spatial slice. For a deterministic support let mᵣ count its edges crossing the cut from fine sup-radius 2r to 2r+1 for r=1,…,R−1. Unit charge requires mᵣ≥1. Rotate every read edge of each cut by the same outward angle. On the support this equals a gauge rotation inside the cut, so D acquires a unit harmonic while |D| stays fixed. Parametrize each cut orbit by one Haar angle and the relative phases. No density term involves two cuts, since two require sup-radius range at least three. Condition on the relative phases, matter, and every other variable. The orbit angles are independent under this conditioning.

For one conditional angular density p put I=E[(∂ log p)²]=−E[∂² log p]. Each Wilson square crosses a given cut at most twice. Bounding the squared frequency by twice the number of occurrences costs at most 2·6·17 per edge. Squaring a route frequency costs at most eight times its incidence. Therefore

    Iᵣ ≤ 204 mᵣ + 8 Σ_{e in cut r} Bₑ .

Periodic integration by parts with the centered unit harmonic gives b²≤I(1−b²) for b=|E exp(iθ)|, hence b≤exp(−1/[2(1+I)]). Write S=Σ 1/mᵣ. Take weights 1/mᵣ² on each chosen edge, so M=S. Cauchy gives

    Σ 1/(1+Iᵣ) ≥ S²/(205 S+8Y).

On Y≤400S this bounds the product of attenuations by exp(−S/6810). The bad event depends only on matter once support is fixed, and has probability ≤exp(−S/10) conditional on all links and auxiliaries. On that event use Cauchy with the second moment above. Returning to the original conditional law is valid since the absolute dressing, the other endpoint and Y are orbit invariant in this conditional integration. The resulting factor for the matter numerator is ≤exp(−S/6810)+√2 exp(−S/20). Divide by C(0) and apply E|D₀D_T|≤Z. The static numerator uses the same argument without matter factors. Both normalized readings are at most

    4 exp(−S/6810) ≤ 4 exp(−(R−1)²/(6810 K₀))

for at most K₀ link reads at the first endpoint. Thus .01 requires K₀≥(R−1)²/40860 since log(400)<6. The originally considered imaginary contour would require analytic control of a nonlinear source. Real orbit integration avoids that assumption.

### Adaptive selections

A classical algorithm can inspect individual links in an order determined by past observations. Partition its final D by the actual queried edge set s. Each piece depends only on s, including the decision to stop. Haar-project each piece onto the desired electric character over interior site rotations. Each projection Dₛ still depends only on s. Their sum is D and Σ|Dₛ|≤|D| pointwise by covariance of the final D and the triangle inequality. A piece missing a cut projects to zero. Apply the bound to the numerator term by term with Dₛ at the first endpoint only, retaining the integral of |Dₛ D_T| until after summation. This handles even a gauge-dependent branch decision. Independent random seeds can be averaged as additional pieces when the average amplitude is the probe.

For |D|≤1 let K be the expected number of distinct links read, including failures. Before normalization replace exp(−(R−1)²/(6810 |s|)) by 6810 |s|/(R−1)² and use |D_T|≤1. By gauge invariance of the marginal, Σ |s| E|Dₛ|≤K. A reading ≥.01 then requires K≥.01 Z(R−1)²/(4·6810). This bound charges rare postselection through Z. Access to matter, a time history, quantum superposition queries or a supplied gauge fixing can change the resource class.

## 2. Why even dense independent plaquette phases fail

Take any integer electric string s, including any added integer cycles, and multiply its character by ∏ hₚ(Uₚ) with fixed arbitrary measurable unit phases of individual spatial plaquette circulations. Combine repeated factors on the same square. Then Z=1. For each odd shell r=1,3,…<R use the following deterministic test.

- If some square incident to a cut edge has maximum absolute Fourier coefficient ≤.99, mark all four edges of that square. Under independent Haar measure on the block the conditional source is that one circulation function times four separate edge phases. Every other square shares at most one edge with the block. The Haar mean has modulus ≤.99 by expanding the circulation, bounding its coefficients by .99 and summing absolute products of edge coefficients by Cauchy and Parseval.
- Otherwise every such square has a unique coefficient of modulus >.99. Replace each by the corresponding unit harmonic with a constant phase. Its Haar L² error is <1/7 since the squared error is below .02. Each replacement adds an integer curl to the reference current, preserving net cut flux one. Choose a cut edge with a nonzero resulting integer label and mark it alone. Its conditional Haar average after replacement vanishes. The original average has modulus ≤4/7 by telescoping over at most four incident spatial plaquettes. This covers the integer null case where a four-edge block estimate alone would fail.

The selected blocks are interior, with radii 2r to 2r+1, and separated by at least three. No route or plaquette meets two. At fixed matter and outside links the measure and the observable therefore factor over blocks. Let n=⌊R/2⌋. Use Y with weight one on marked edges. With M≤4n the event Y>1600n has probability at most exp(−n/5) conditional on all links and auxiliaries. Otherwise at least half the blocks have B sum ≤3200. On each such block the variable part of the log density has absolute value ≤4·6·17+3200. The conditional density dominates exp(−7216) times normalized Haar. Splitting off this uniform mass gives attenuation ≤1−exp(−7216)/100 per good block. Consequently

    max(|A|, |C(T)|/C(0)) ≤ 4 exp(−n exp(−7216)/200).

The rate is strictly positive and extremely weak. No useful simulation-scale exclusion follows. This covers the principal-branch phase below, regardless of the choice of spanning surface. In the original branch argument, rounding the real weights of plaquettes to nearest integers forces a residual coefficient at least 1/8 on some square per spread-out cut, since an edge with integer flux ≥1 in modulus differs from a flow of magnitude ≤1/2 by at least 1/2. The Fourier replacement argument above also covers nonlinear single-square changes. Functions jointly coupling nearby circulations need not factor and are outside the claim.

## 3. A constructive control with the same plaquette means

Use the same pinned cube but sample each unpinned fine link as an independent phase ±θ with equal probabilities, followed by independent Haar gauge rotations at interior sites. Choose ρ=cos θ with ρ⁴=15/16 or 31/32, so θ<π/4. Every bulk elementary plaquette has exactly the desired mean. The real sum around each square has magnitude <π before the rotations. Its principal argument after the rotations therefore returns that same real sum. Conditional block laws here lack the uniform positive density of the disk. The real-lift identity fails for unrestricted compact noise because a full-turn shift of a real link is invisible to every compact reading but changes a fractional line phase. This rival matches neither the disk determinant nor its force constraints. Its static rectangular work is independent of separation after taking time large. It does not propose a new bulk charged particle.

Take a unit real flow f from the origin to the wall and an integer axial reference string s. Their difference is the boundary of real plaquette weights β modulo tangent wall edges. One construction sweeps each transverse edge of the difference in the positive axial direction to the wall. The residual axial edges vanish by divergence, starting at the origin plane. Use the actual compact observable

    D = U_s exp(i Σ βₚ Arg Uₚ).

It transforms by the reference charge, has unit norm, requires no rejected samples and uses only spatial links. In the rival ensemble it equals the gauge endpoint phase times exp(i Σ fₑ θₑ) using the independent real noises. The two-step reading is exactly

    A = ρ⁴ ∏ cos²(fₑ θ) ≥ ρ^(4+2 Σ fₑ²)   for |fₑ|≤1.

The temporal line has four fine links. For the inequality log cos(θ√x) is concave on [0,1], since tan y / y increases for 0<y<π/2. Its chord gives the bound. The stopped Pólya flow with squared norm below four already gives a positive reading. We reduce the support cost next.

### A thinner tube

Use fine longitudinal coordinate x=0,…,L. Start width one. In block j≥0 let b=2ʲ and use b+⌈b²/(j+1)²⌉ columns. The column at zero-based index k within the block has width min(b+k,2b). This grows by zero or one per step and never exceeds x+1. At column x choose the transverse site (⌊u wₓ⌋,⌊v wₓ⌋) for independent uniform u,v on [0,1), shared by all columns. Move one axial step, then increase each transverse coordinate as needed in fixed order. Stop as soon as the axial step reaches the wall. Take f to be the mean edge flow. At width w each move type carries at most one unit total with no edge receiving more than 1/w² by independence of the transverse coordinates, including the already updated first coordinate. Thus

    Σ fₑ² ≤ 3 Σⱼ (2⁻ʲ + (j+1)⁻² + 4⁻ʲ) < 16 .

In particular A>ρ³⁶>1/2. This is the exponential of the mean lifted phase. The arithmetic average of path characters is a different source. At depth L within block j≥1 the previous block gives L≥4^(j−1)/j² and j≤log₂(L+1). The tube width squared is at most 16 L j². Sweeping to the wall never enlarges its transverse extent. Reading the containing box costs O(L² log² L) links with exact phases. The cost counts link queries only. The probe assumes prescribed real weights, wall geometry and common spatial orientation. Precision, computation and state preparation are additional resources.

## Review boundary

**Proved in Lean** are discrete flux, branch, block separation, budget, Fourier deficit and circulation implications after clearing common denominators. **Certified by Z3 and exact arithmetic** are the continuous scalar guards, caps, calibration bounds, 64 parity classes, finite adaptive gauge projection, integer and nonseparable controls, and six finite tube reconstructions. The initial checker used a maximum over an empty set at L=2. The spread test now starts when such an edge exists. The integer harmonic null is satisfiable, with the zero mode canceled by edge phases in 625 explicit checks. The nonseparable rank witness is only a limit on the factorization argument.

[Run](replay.sh) with Lean 4.19 and Python with Z3. The probe, conditional independence, Fourier, measure, transfer and infinite-depth arguments are analytical reductions outside the proof assistants. I derived the rotation and product attacks independently using the previous walk bounds and rechecked their constants. No direct measurement of a disk upper edge or long-range force was made. The .194267 charged and .388534 independent pair floors remain. The next falsifier is a gauge-covariant phase using coupled circulations and branch correction over growing regions, with static reading bounded away from zero **in the disk**. For signed phases a further matter comparison is needed. The positive-coefficient conversion of LAW-0198 cannot simply be assumed.
