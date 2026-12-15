# LAW-0198 · Does an exponential sum of strings reveal an electric particle?

**Certified inequalities conditional on the analytical reductions here.** I tried to break the [sparse-source obstruction](../../LAW-0197/compact/README.md) by retaining every path in its three-dimensional Pólya flow. The normalized spectral weight in each bounded energy interval still goes to zero as the walls recede. The many paths that fill the solid angle dephase. A few nearly straight paths dominate the norm.

A second result turns the open bulk upper edge question **for any positive spatial Fourier dressing** into a static two-step test with the same end caps. This is a necessary as well as sufficient test. The Pólya source fails it. No uniform upper bound on the isolated electric mass follows. The [earlier bound](../../LAW-0196/compact/README.md) for a charge reaching the wall takes the other order of limits.

[Design](plan.md) · [Added edge question](extension.md) · [Lean](Pairing.lean) · [Z3](guards.py) · [Exact checks](check.py) · [Replay](replay.sh)

## Static criterion for the isolated edge

Keep the compact face disk at N=256, m=.1, both plaquette calibrations and any g>0, with the same killed box, pinned spatial boundary, stationary vacuum and assumed positive transfer. Work in coarse lattice units with background pitch and duration. Fix one flavor and one replica. Write H=dI−B for the matter precision, d=1.51, G=H⁻¹. Retain the old bounds |Gᵢⱼ|≤1, Gᵢᵢ≥1/d from the flat comparison. The measure includes det(H)^(−N), the auxiliary disk fields and the compact gauge action.

Let D be a spatial dressing relative to the wall, a finite sum of integer link characters with nonnegative coefficients. Use translates at the same location at times 0 and T. Write F for their product with one conjugated, oriented so FGₓᵧ is gauge invariant. Let Z=E|D|²>0 and C(T)=E[FGₓᵧ]. At T=2 use the straight two-hop transporter U from x to y in the expansion of Gₓᵧ. Define A=E[FU]/Z. Then

    A/41000 ≤ C(2)/C(0) ≤ min(320 √A, 104 A [5 + log(1/A)]) .

The last term is zero by continuity at A=0.

In particular a depth-independent lower bound A≥a>0 implies an upper edge of log(41000/a)/2 for the **bottom** of the normalized charged spectrum in any limiting measure. The two-step Laplace moment survives even if some weight escapes to infinity. Conversely A→0 loses every bounded interval, since the weight below energy E is at most exp(2E) C(2)/C(0). This equivalence concerns the spectrum seen by these operators. A nonzero overlap would still require checking spatial localization to interpret the state as an isolated bulk charge. A conventional rectangular Wilson loop with time sent to infinity first is a different measurement.

### Marking a return in the sea

**Analytical reduction.** Work first in finite killed space-time. At fixed auxiliary radii expand the exponential of N Σₙ Tr[(B/d)ⁿ]/n over collections of labeled closed walks. Expand Wilson terms as well. All phases are characters of links and auxiliary angles. Haar integration with each term of FU selects configurations with nonnegative weights. Absolute convergence follows from the finite flat comparison. Include the radii and divide by the original partition function and Z. The resulting positive measure μ has mass A. The straight path in G gives C(2)≥k² E[FU]/d³ with one-hop weight k=1/108. Also Z/d≤C(0)≤Z.

Count occurrences J of the **two** specified consecutive reverse hops y→z→x inside single cyclic walks, including occurrences wrapping around their starting point. Summing a marked occurrence over an n-step trace cancels 1/n by cyclicity, including for periodic words. The remaining n−2 steps sum to dGₓᵧ after summing lengths. The reversed path cancels U. The exponential series accounts for all other unmarked walks. Hence

    ∫ J dμ = (N k²/d) C(2)/Z .

Let L count occurrences of the first reverse hop alone. J≤L. Multiply this one oriented hop by a variable s near 1. The determinant weight relative to s=1 becomes

    [1−(s−1) w]^(−N),    w=k U_yz G_zy .

Here U_yz is its unit phase. This follows by the rank-one determinant identity. The absolutely convergent series admits derivatives near 1 in each finite box. Apply (s ∂ₛ)² at 1 and integrate. Since |w|≤k and E|F|≤Z by Cauchy,

    ∫ L² dμ ≤ N k + N(N+1) k² .

Cauchy on μ gives the advertised upper conversion. This is where positivity of the dressing coefficients is essential. **Sharpening.** Mark the first hop by s=exp(1). Absolute convergence still holds. At flat phases and maximal switches the killed positive walk already converges, and summing the further rank-one insertions costs a geometric series with ratio at most (s−1)k<2/108. This follows by separating the original walk between successive extra insertions at the marked edge. Hence the determinant identity applies up to this value of s. The absolute integral is bounded by (1−2/108)^(−256)<exp(5). Jensen for the probability μ/A gives

    exp(∫J dμ/A) ≤ ∫exp(L) dμ/A ≤ exp(5)/A .

Thus the charged and static ratios have the **same exponential depth rate** whenever one such finite rate exists. It suffices to squeeze their negative logs using the two inequalities (for the reverse implication use that log(5+x)=o(x)). The constants are volume independent, so the moment inequalities pass to the stationary limit. No pure gauge approximation or independence of vacuum loops is used.

## Full Pólya dressing

Start at the origin in the positive octant. At vertex x after n steps choose axis i with probability (xᵢ+1)/(n+3). Advance one coarse step on that axis by two fine links. Stop at the first coordinate equal to R. D sums the corresponding characters with these probabilities. The squared mean fine-link flow remains below 4 by the [previous computation](../../LAW-0197/compact/README.md). This is the full distribution on directed paths. It includes every ordering of the steps before the last one.

Group by terminal point, with exit coordinate R and transverse counts b,c<R. Set t=b+c. For fixed exit direction the prefix is a uniform permutation of A₀=R−1 axial and t transverse letters of the stated colors. Multiplying transition probabilities and counting these permutations gives endpoint weight

    wₜ=2R/[(R+t)(R+t+1)(R+t+2)] ≤ w₀ .

A single axial path has weight w₀. All cross terms in Z are nonnegative by the expansion above, so Z≥w₀². This polynomial floor is important.

### Conditional dephasing

In every prefix group adjacent positions into pairs starting with the first. Leave a possible last letter alone. Average first over the exchanges within each pair. Distinct directions i,j yield two paths around a coarse square, with squared modulus of their average equal to (1+cos θ)/2, where θ is that circulation. The resulting squared modulus factors over pairs because both orderings end at the same vertex. Jensen bounds the squared modulus of the group average by the mean of those products.

Each such square uses only free links since the prefix is interior. Different pairs use disjoint fine edges, with tail coordinate sums 4j through 4j+3 in pair j (zero based). Condition on every variable except one fine edge of one such square. The [LAW-0197 tilt](../../LAW-0197/compact/README.md) applies even in this conditional integral. Translate this one link by ih with sign damping the character. Only this integration variable is deformed. The real-part and determinant bounds hold pointwise in all other variables. In detail, with B₀=9 or 17, h=1/(6B₀+256·20/27), v=cosh h−1, the loss exponent is at least

    h−6 B₀ v−256·(20/27) v/(1−9v) > .001714 .

The link incidence cap 5/27 and row cap 9 are inherited. A route cannot traverse this one edge twice in the same direction. Here the observable is a character without a propagator, so there is no inverse prefactor. Thus even conditionally the factor has mean below 19983/20000. Integrate one factor at a time by conditioning under the original law. No independence between plaquettes is required.

### Random matching and the denominator

Temporarily label all letters. A uniform permutation gives a uniform matching, adding one dummy at the end for odd length. Reveal partners of still unpaired transverse letters for ⌈t/4⌉ draws, taking the least remaining transverse label. After j<t/4 draws at least t−2j>0 transverse and A₀−j axial labels remain. There are at most A₀+t−2j possible partners of the selected letter, and t≤2A₀. Thus the chance of an axial partner is at least 1/4. Each success forces a distinct mixed pair. The conditional expected attenuation factor per draw is at most 79983/80000, even discarding every other gain. For the unweighted class average Dᵦ꜀,

    E|Dᵦ꜀|² ≤ (79983/80000)^⌈t/4⌉ ,
    ||Dᵦ꜀||₂ ≤ exp(−t/40000).

Here the class average is normalized to one at flat links. There are at most 3(t+1) classes for each t. Consequently

    ||Σ_{t≥m} wₜ Dᵦ꜀||₂ / √Z ≤ Σ_{t≥m} 3(t+1) exp(−t/40000)

with the left sum over all classes. In particular Z is of order R⁻⁴ up to volume-independent constants. This bounds a ratio of norms, without treating different paths as orthogonal. For any fixed m the rest of the source is polynomially sparse and loses bounded-energy overlap. Let m grow after the depth limit.

### Explicit bound

For R≥4 split at t≤R/3000. The number of low-t paths is at most

    3 Σₜ binom(R−1+t,t) 2^t
    ≤ 3 x^(−R/3000) (1+2x)^(R+R/3000)
    ≤ 3 exp(.00328 R),    x=1/8192 .

The first sum is restricted to low t. Enlarge the upper binomial index to R+⌊R/3000⌋ before summing. Apply the earlier sparse bound 2n exp(−.0034(R−1)) to this low part. Its equal-time norm with the matter field is at most the full one by positivity of Fourier contributions. The high part has gauge norm at most exp(−R/120000000) by the triangle inequality and unit total path probability. Its matter norm squared is no greater, since Gₓₓ≤1. Use the squared triangle inequality for the two contributions in the positive transfer form at T≥2 and w₀≥1/R². This yields

    C(T)/C(0) ≤ 24 exp(−.00012 R) + 3.02 R⁴ exp(−R/60000000).

The bound falls below .01 by R=8,000,000,000. This very large sufficient example is a certificate from inequalities, with no simulation at that size. The corresponding effective energy −log[C(2)/C(0)]/2 grows at least linearly asymptotically. A crude upper estimate at finite R is

    −log[C(2)/C(0)]/2 ≤ −log w₀ + (log d)/2 + (R+1) log(108d).

Retain the same axial dressing at both ends and the matter walk following it to the wall, moving two coarse steps along the pinned wall and returning. Its phases cancel. Use C(0)≤1. This upper estimate diverges and cannot supply the desired bulk upper bound.

## Adversarial checks and limitations

- All links set to one give D=1 for every R. This null control violates conditional phase loss. Replacing compact links by their mean flux misses the suppression.
- The three straight rays alone are covered by the old sparse bound. Their presence in the larger probe here is what protects its normalization. A deliberately balanced endpoint, for example (R,R−1,R−1), retains the numerator attenuation but loses this denominator floor. The present argument makes no decision on its normalized visibility. Such postselection changes the supplied path distribution.
- More generally any positive mixture of permutation-uniform prefix classes with a subexponential norm floor is excluded by the same split. This generalization uses the bound on high classes and the count of low paths only. An energy-finite candidate in this class must have exponentially small norm before normalization at unit total coefficient. Evaluate its static ratio A next. Signed dressings and time-extended sources remain outside the static equivalence proved here.
- The isolated line floor .194267, independent-pair floor .388534, shallow neutral window, undecided large-distance force and open nuclear spectrum remain as before. The conducting-face upper bound 2.592960 is not a bulk homogeneous bound. Counts and radar do not set these lattice scales. A fundamental metric is still allowed.

**Proved in Lean** are the exposure budget, one-step attenuation arithmetic, iteration on common-denominator weights, edge-layer separation and endpoint comparison. **Certified** by Z3 and exact arithmetic are conversion constants, scalar inequalities, the two tilt margins and entropy and depth estimates. Direct enumeration checks all 220503 stopped paths at R=5 as well as smaller boxes. A separate cyclic trace enumeration includes periodic words. The replay rejects an unjustified exponent increase. A development check of the mixed-term inequality failed without nonnegative diagonals (take both −1 with zero cross term). The final check imposes the actual positive transfer condition. An attempted direct Lean automation of the weighted variance step did not close. Z3 verifies its finite positive-measure induction instead. Operator, transfer, combinatorial distribution, contour and limiting arguments are analytical reductions outside the proof assistants. The independent reviewer reused LAW-0197 bounds and independently derived the matching and loop arguments. Run `bash replay.sh` with Lean 4.19, Python and Z3.
