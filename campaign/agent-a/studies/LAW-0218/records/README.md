# Which gravitational coefficient can two record readers identify?

[Plan](plan.md) · [Lean](Coincidence.lean) · [Exact tests](verify.py) · [Results](verify.log) · [Replay](replay.sh)

**Operational challenge to [Agent B #471](https://github.com/prabhatg/no-time-physics/pull/471).** A sixth-power pair count does generalize to invariant processes with finite local count variance. The bounded coincidence flag has the same leading power when exact null pairs exist, yet even matching both intensity and the entire null coefficient leaves its amplitude undetermined. Counting the actual propagation edges enables a finite-variance measurement in the [previous chart](../../LAW-0217/chart.md) if its labels are supplied. Ignoring which pairs propagate overstates the leading stress moment by **36.84%** there.

## A universal small-diamond limit

**Analytical reduction, Lean integral limit.** Use an external open diamond D of duration T in flat 3+1 dimensions. Its endpoints are outside the sampled sites. Assume a stationary simple proper orthochronous Poincaré-invariant point process with positive finite intensity λ and finite ordinary second moments in bounded windows. Let N count all its sites in D. At a typical site let c be the coefficient of the future null sheet δ₊(σ)d⁴x, σ=t²−|x|². Here c counts every partner. Ordered pair exchange gives the same past coefficient. Then

    E N = λπT⁴/24,
    E[N(N−1)] = λc π²T⁶/288 + o(T⁶).

Indeed the null contribution is exact at any T. For each later endpoint of proper depth τ from the diamond bottom, the past sheet inside the diamond has mass πτ²/4. In radial null coordinates u=t−r,v=t+r, multiply by π(v−u)² du dv/2 and integrate 0<u<v<T, with τ²=uv. This gives π²T⁶/576 per orientation by the [previous Lean integral](../../LAW-0217/records/Tiny.lean).

The remaining Palm pair measure is locally finite by the ordinary second moment. To see this, sum over roots in a fixed box and partners in the box enlarged by the desired compact offset set. Off zero displacement disintegrate it over signed squared separation s and timelike orientation into invariant sheets δ(σ−s)d⁴x with the applicable time sign restriction. This uses uniqueness of homogeneous orbit measure. More explicitly, weight the locally finite measure by a strictly positive integrable function to disintegrate a finite measure, undo the weight, apply conditional uniqueness on a countable dense subgroup, then use continuity on compact tests. Each orbit coefficient measure is finite near zero. A compact test covering a time strip away from the origin and both signs has sheet mass uniformly bounded below there by integrating the spatial radius.

The contribution of one sheet to the double integral over D, divided by T⁶, is the corresponding unit-diamond integral at s/T². It vanishes for |s|≥T², since any two interior points have |σ|<T². It is uniformly bounded. The overlap volume is bounded by the diamond volume, and the spatial delta integral at fixed time difference t is bounded by 2π√((t²−s/T²)₊) for |t|≤1. [Coincidence.off](Coincidence.lean) proves convergence of the remaining integral to zero by domination along any sequence T→0, with u=|s|, tⱼ=Tⱼ² and finite off-null measure on 0<u≤1. No assumed density near zero or hard gap is needed. There is no universal finite T error rate asserted. Failure of finite second moments would invalidate the argument.

## Why a bounded flag also scales, but has its own coefficient

**Analytical geometry and point process argument with Lean inequalities.** Let L count distinct null lines with at least two observed points in D. Mark each oriented future null pair X,Y with the locally finite subset of real z for which X+z(Y−X) is a site. The mark is Poincaré invariant. For every measurable mark class the restricted pair measure is invariant and dominated by the unrestricted one, so transitivity gives a constant multiple of d⁴X δ₊((Y−X)²)d⁴Y. Thus the law of the mark factors from these coordinates. For each pair let k be the number on its marked line inside D. Summing 2/[k(k−1)] over future pairs gives L. Scaling the endpoints and D by the same T preserves k at fixed mark, so E L=bT⁶ exactly, with 0<b≤λcπ²/576 if c>0 and b=0 otherwise.

A finite combinatorial bound controls multiple lines. Write Q for the number of unordered non-null pairs inside D. Then

    |L−1{N≥2}| ≤ 2Q.

If all pairs are null the claim follows from collinearity. If L=0 or N≤2 the test is immediate. Otherwise, on each occupied line containing k sites with 2≤k≤N−1, every outsider can be null-related to at most one site on that line. Being null-related to two forces collinearity, by orthogonality of two null vectors in signature (1,3). Let mᵢ count non-null partners of point i. Thus the sum of mᵢ on the line is ≥(k−1)(N−k). Weight this sum by k−1 and sum over lines to form I. Each line gives ≥N−2 by [perLine](Coincidence.lean). At point i the sum of k−1 over incident lines is exactly N−1−mᵢ. Hence by [perPoint and lineBound](Coincidence.lean),

    L(N−2) ≤ I = Σᵢ mᵢ(N−1−mᵢ) ≤ 2Q(N−2).

Since E Q=o(T⁶), [boundedFlag](Coincidence.lean) gives Pr(N≥2)=bT⁶+o(T⁶). This proof avoids needing the conditional distribution of off-line sites under large boosts.

**Counterexample to a universal flag amplitude.** Compare one full hard chart plus an independent Poisson process of equal density with four independent copies of that same chart each retained with probability 1/2 per site. Both superpositions are stationary and mixing under the parent hypotheses. Both have density 2λ₀ and c=c₀/2. Cross pairs from independent samples have diffuse displacements and contribute O(T⁸) to the factorial moment and at most that order to the flag. The first model has leading flag coefficient b₁ of the original chart. The second has coefficient 4b₁/₂. Conditional on n sites of one original chart, a half-thinned flag occurs with probability 1−(n+1)/2ⁿ for n≥1. Four times this is one for n=2 and at least two for n≥3. The [hard chart has positive probability of three or more](../../LAW-0217/cusp/README.md) in any small diamond. Within its gap each n≥2 has probability exactly proportional to T⁶ by inserting the extra mark condition k=n above. Hence 4b₁/₂>b₁. This counterexample was developed after the initial geometry check.

## Eliminate diameter, align the selected edges

Write D₀ for **twice** the number of selected future null pairs inside the diamond, with the selection rule applied to the entire process before windowing or detection. Assume its invariant Palm coefficient is cₑ. If every selected link has fixed weight w and there is no additional null contribution then d=w cₑ. The positive J convention of the gravity benchmark requires M₂=2πd. Using the exact selected pair expectation gives

    E D₀ / (E N)^(3/2) = √(π/6) cₑ/√λ,
    d/(w√λ) = √(6/π) E D₀ / (E N)^(3/2).

This eliminates the background duration of the diamond. With raw counts only, the asymptotic result concerns c instead of cₑ. No absolute d follows unless w√λ is specified independently. Dimension, count normalization and edge labels matter. A global dilation sends cₑ to cₑ/ℓ² and λ to λ/ℓ⁴ and leaves the count ratio unchanged.

**Arb under inherited inputs.** The [unit chart](../../LAW-0217/intensity.md) has λ≈1.63766026526. The saturated coefficient is cₑ≈.756805933525 and c/cₑ=ζ(2)/ζ(3). Its ratio cₑ/√λ is .591388156 and its selected count ratio .427929212. With the fitted w≈.013679175774 one reconstructs M₂≈.06504656, while raw pairs give .08901184. This is a calibration consistency test. It does not derive w or the gravitational coupling.

## Unknown efficiencies and the cost of measurement

**Lean and Z3 conditional tests.** Suppose two readouts independently register each site with probabilities p,q. Settings can have different efficiencies. Within each setting they are constant and independent over sites. Let A,B be their counts, O the count seen by both with authenticated identities and D twice the selected edges seen by the first readout with both endpoints detected. The saturation tag is fixed on the original preparation. Redefining edges after censoring would invalidate the formulas. Denote ensemble means by angle brackets. [efficiency and chord](Coincidence.lean) give

    cₑ²/λ = (6/π) ⟨D⟩² ⟨B⟩ / (⟨A⟩³ ⟨O⟩),
    X = ⟨A⟩²/⟨D⟩ = λT²/(2cₑ).

The second identity needs just one readout. With two readouts a correlated detection rival is still possible. In the full process use p=q=1/2 with joint probability 3/8. In the rival first physically thin the event process by 2/3 retention and then detect independently with p=q=3/4. The entire four-outcome law per original point is identical by [Z3](verify.log), including silence. Assign inherited saturation tags to surviving pairs. All recorded joint statistics coincide but cₑ and d at fixed w in the second world are 2/3 of those in the first. The rival assumes an unseen parent process and inherited tags. Requiring independent readouts in both worlds excludes this specific construction.

**Separate clock and ruler.** Repeat the [external station geometry](../../LAW-0217/records/README.md) with T₀=.5 and the same units. The clock uses chords C,A with squared durations .125,.25. The separate arm uses new A,B,U,V with squared durations .25,.36,.2375,.1275. Read each relative duration as √X. Use C/A for the clock. In the arm set k=(A+B)/2, Δ=(U²−V²)/(4k), arm/k=√(k²+Δ²−(U²+V²)/2)/k using these chord estimates. The arm uses neither clock label C nor an external synchronization reading. The dynamics still supply static stations, light speed, tags and geometry.

[Arb boxes](verify.log) use p=(.55,.9) for the clock, (.9,.75,.6,.5) for the arm and q=.7 for both. Every mean may vary independently by ±.5%. No actual shots or synthetic lattice draws were made.

| Quantity | Ensemble target | Certified upper relative error in box | Ignoring loss, fourth-root volumes |
|---|---:|---:|---:|
| Clock ratio | .707107 | 1.52% | .625194 |
| Arm ratio | .636364 | 3.88% | .711108 |
| cₑ/√λ | .591388 | 1.79% | — |

**Finite variance, large sample cost.** Each diamond above lies inside the hard gap. All its sites form a single null chain. A saturated pair is consecutive since its span is saturated and the sum of the two heights exceeds two almost surely. An intermediate on that line would require positive integer coefficients in their basis. Thus D≤2(A−1) when A≥1, with D=0 otherwise. [variance](Coincidence.lean) gives D²≤4A(A−1). Unlike raw factorial counts with divergent second moment this admits an explicit variance bound. If a readout has efficiency u its second moment is u E N+u² E[N(N−1)]. For D use 4p² E[N(N−1)]. Across 24 means the resulting second moment to squared mean ratios are below 248713.

Use 21 disjoint blocks of 10¹¹ independent preparations per label, all attempts counted. Take the median of each variable's block means separately. Chebyshev bounds each block's chance of >.5% relative error below 1/8. A union bound over sets of 11 or more bad blocks and over 24 estimates gives total failure probability below .00110 by [Arb](verify.py). This sufficient budget of **12.6 trillion offers** is deliberately conservative. Unknown smaller efficiencies need larger or independently justified budgets. Finite-offset samples of one mixing realization are not assumed independent. Invalid ledgers, missing launches, zeros in the inferred denominators and incomplete runs require no decision. No irreversibility or detector energy model is supplied. A fundamental metric with identical records remains possible.

## Verification boundary

Run bash records/replay.sh from the parent setup. [Coincidence.lean](Coincidence.lean) uses Mathlib 4.19.0 and contains eight theorems. Its first compile required marking the real-valued expectation definitions noncomputable. [Code](verify.py) uses exact Z3 tests and Arb enclosures conditional on the [parent constants](../../LAW-0217/constants.log). Haar disintegration, transitivity, incidence summation, detector independence and reduction to concentration inequalities are analytical outside Lean. The [driver](replay.sh) verifies the prior and recomputes all checks.
