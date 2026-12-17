# Does the compact face vacuum support long-distance work?

**Certified finite bounds conditional on the analytical reductions below.** In the actual two-flavor compact disk with m=.1, arbitrary g>0, assume the open boxes have a reflection-positive homogeneous limit retaining the matched plaquette mean. The unsubtracted charge-one static potential at any integer coarse separation R≥1 is strictly positive and bounded uniformly in R. Its asymptotic string tension is zero. At N=256 the two calibrations and [previous neutral exclusion](../../LAW-0194/disk/README.md) can now be tested together.

| Plaquette mean | N | Static potential lower | Static potential upper | Charged energy lower |
|---|---:|---:|---:|---:|
|15/16|128|.003337|7.48106|.166933|
|31/32|128|.002527|6.93146|.166933|
|15/16|256|.002043|7.48106|.172424|
|31/32|256|.001708|6.93146|.172424|
|31/32|320|.001470|6.93146|.173950|

The lower static cost includes probe self energy. For R≥2 every listed static lower bound doubles by a second tilt. The force increments are nonnegative, decreasing and summable. The limit of R² times the force remains undecided. Exponential screening and a Coulomb tail both obey these envelope tests. The charged energy lower bound applies to the normalized dressing class below. A screened probe energy cannot simply be substituted for an isolated dynamical charge mass.

[Protocol](plan.md) · [Refinement](extension.md) · [Calibration extension](calibration.md) · [All rows](table.txt) · [Independent checker](check.py) · [Lean](Force.lean) · [Z3](smt.py) · [Replay](replay.sh)

## One state and two meters

Use the [same face operator](../../LAW-0190/stability.md) and [killed boundaries](../../LAW-0194/disk/README.md). Times, spatial steps and energies below are coarse lattice units. For a rectangular loop C on matter rails let W(R,T) be the expectation of the product of its 4(R+T) fine transporters. Measure

    μ = mean fine temporal plaquette cosine = 1−1/M,   M=16,32,
    V(R) = lim_{T→∞} −log W(R,T)/T,   F(R) = V(R+1)−V(R).

Take the vacuum limit first at fixed rectangles. Use invariance under coarse translations, axis permutations and reflections through the coarse and halfway planes. Reflection positivity for cut Wilson lines is assumed with these same cuts, as in the enlarged transfer construction. Equivalently use halves joined at fixed endpoints on a reflection plane, prior to gauge averaging. The limit must retain the measured μ. We do not infer these properties from an average over unrelated phases.

### Local calibration

For fixed disk radii expand the log of the link and angle density about dI, d=1.51. The remaining matrix contains K and the two switches. Every closed path gives a nonnegative coefficient times a cosine of a linear combination of link and switch phases. The series converges absolutely on finite killed boxes, dominated by flat links and maximal switches. Consequently all character means are nonnegative by the exponential series. Increasing a cosine coefficient increases every cosine mean. Indeed the covariance numerator is half the integral on two copies of the product of two cosine differences. Substituting the two angle vectors x+y and x−y preserves normalized Haar. Each difference becomes −2 sin(a·x) sin(a·y). Expanding the double exponential in 2 cos(k·x) cos(k·y) leaves a sum of squares. In particular every fine square has mean at least I₁(b)/I₀(b) at Wilson coefficient b=Nβ₀, by keeping only that one interaction. This comparison holds before integrating the radii. At B=M/2+1 this exceeds the target by a rational Bessel series test.

**Post-plan entropy improvement.** At b=0 compare the integrated weight w with Haar. The relative entropy is at most sup log w−E_Haar log w. Use V₀ matter sites. At flat links and maximal switches the two blocks have diagonals 1.5 and 1.52 before subtraction of K. Let pⱼ be the return of j one-dimensional (1,4,1)/6 steps. The ceiling per flavor, replica and site is

    −log d + 1/45000 + P,
    P = Σ_{j=1..50} (1+(150/152)^j) pⱼ⁴/(2j) + 1/(8·50²).

Indeed log(d²/(1.5·1.52))/2 < 1/45000. Killing reduces closed-walk counts. The tail follows from pⱼ²≤1/(2j) by the [previous induction](../../LAW-0194/disk/README.md). Jensen in the normalized disk prior, then convexity of −log over eigenvalues and Haar, give a floor −log d−log(1−r). Identical shortest-path pairs in K alone give

    r = (150/151) Σ_{k=0..4} binom(4,k)/(81 k!) .

Other terms in the expected diagonal are nonnegative. Using four terms of −log(1−r) makes the entropy less than 2N·.133 V₀.

Under Haar there are at least 48 V₀ jointly independent temporal plaquettes by [axial gauge](../../LAW-0193/meter.md). At t=M/2 the entropy needed to reach the target is at least 48 V₀ [t μ−log I₀(t)]. The bracket exceeds 1.43 and 1.79 respectively. This proves endpoint separation through N=256 for both and through 320 for the second. The earlier quadratic cost fails at 256 even with the sharpened budget. Full support and pressure convexity give a unique finite-box calibration between zero and B. No bound on the infinite-volume uniqueness is needed.

## Lower work from a line-supported complex shift

Select only the first fine temporal link of each coarse step on one side. Choose the sign of a common imaginary shift h so the loop acquires exp(−hT). At most 6T plaquettes pay b v each in real exponent, v=cosh h−1.

Let H be the full two-flavor precision before this shift. The Hermitian part of the shifted matrix differs from H by a perturbation E. Each K path runs from one corner to a center and back to a possibly different corner. A selected link has all spatial coordinates even and goes from even to odd time. It can occur only at a corner endpoint, first or last. If repeated, its signs cancel. No path crosses two distinct selected links. Thus |E|≤vQ entrywise. In each flavor Q is dominated by a nonnegative star matrix plus its transpose, one outgoing star at each selected corner, counting paths beginning with that link. The star row mass is at most

    c = Σ_{k=1..4} binom(3,k−1) 2^(k−1) (k−1)! (2^k k!) / (54·2^k (k!)²) = 5/27.

The factor accounts for the specified first step and all endpoints. Star rows translate with the selected corner in the full lattice.

The unshifted |H⁻¹| is dominated entrywise by the maximal real-switch flat inverse G*. Its flavor row sum is the massless D, and each entry is bounded by D(0)≤1. The sum along any parallel time line is bounded by

    (2/3) Σ_{j≥0} pⱼ³ ≤ (2/3)[1+3/(2√2)] < 2 .

This uses unimodality of the one-axis walk. Thus the infinity norm of G* Q is at most 4c, by summing the stars and each translated endpoint family separately. Also Tr(G*Q)≤4cT including both flavors. These are the required transverse transience bounds. A uniform bulk perturbation would instead encounter the unbounded massless row sum.

For 4cv<1 the Hermitian part remains positive by the spectral-radius bound, uniformly along the shift. Its determinant is a lower bound on the absolute determinant of the full shifted precision by conjugating the skew part with the inverse square root. Expand the relative log determinant of the Hermitian part. The j-th trace is bounded by vʲ Tr((G*Q)ʲ) ≤ vʲ(4c)^(j−1)4cT. For this last step Q can be taken as the full symmetric star majorant and G* positive definite on the finite killed box. Its product has real eigenvalues of either sign. For every j≥1 use the entrywise bound. Every entry of (G*Q)ʲ is at most (4c)^(j−1) times the maximum entry of that column of G*Q. The sum of these column maxima is ≤4cT by the total star mass and G*≤1. This avoids assuming that the eigenvalues are nonnegative.

Simultaneous contour translation is now legitimate on the finite torus of phases, with no poles along its homotopy. After dividing by the original positive integral,

    −log W(R,T)/T ≥ h−6Bv−4Ncv/(1−4cv).

Take h=1/(6B+4Nc+1). The checker uses v≤h²/[2(1−h²/12)]. The bound is independent of R and of the radius realization.

**Post-plan strengthening.** At R≥2 apply opposite shifts of magnitude h simultaneously on the two sides. No elementary square or corner-to-center-to-corner path can contain shifted links from both rails because a hop spans at most one coarse spatial step. Both the linear gain and Wilson cost double. The star majorant is a sum of the two translates. Replace 4c by 8c in both occurrences in the determinant penalty. The independent check verifies that the revised bound exceeds twice the rounded lower entry in every row.

## Upper work from inserting a matter loop

The crucial issue is whether a gauge-invariant static separation can cost unbounded energy at fixed nonzero dynamical charge. We insert a single oppositely oriented closed charged walk. Every estimate below is at fixed R and growing T.

**Insertion.** Pick a root at the start of the opposite rectangle and one flavor. Split from the log density the rooted pure-K trace terms Γ=N Σ_{n≥2T} (Kⁿ)ₓₓ/(n dⁿ). Each has nonnegative Fourier coefficients. The remainder does too, since only these terms at this root are removed from the trace expansion. The sup norm of Γ is bounded by N Σ (150/151)ⁿ/n, independent of volume. Expand the exponential of Γ in the loop numerator. Every integrated term is nonnegative, by Haar projection and positive radial weights. The insertion ⟨W_operator Γ⟩ multiplies the j-th term by j. Consequently

    T² W(R,T) ≥ ⟨W_operator Γ⟩ − o(exp(−aT))

for every fixed a>0. The discarded j>T² tail is bounded by the factorial tail of j‖Γ‖ʲ/j!, since the integral of the uninserted remainder is at most the full partition function. This moment argument avoids dividing the charged observable by a fluctuating path weight.

**Paths.** On the horizontal ends choose a single straight k=1 hop per coarse step, of amplitude 1/108 in K. On each temporal leg allow all K paths joining successive rail corners. Divide their sum by d and close each with the inverse straight two-link transport, defining a one-slab polynomial Pₜ. The second leg has opposite orientation. Before each prescribed hop also allow 0 through T self hops made of identical outgoing and returning paths. They have constant total K weight per step

    c₀=Σ_{k=0..4} binom(4,k) 2^k k!/(54·2^k (k!)²).

All such rooted paths are distinct by their nontrivial hops and the intervening runs. Even for paths whose holonomies coincide the trace counts their separate terms. The length factor 1/n costs at most a polynomial since n≤2(T+R)(T+1). The self runs give a factor Σ_{j=0..T}(c₀/d)ʲ per step.

**One slab.** Coarse translations, reflections and cubic symmetry give at most four spectator parity classes per orientation of fine square with equal class frequencies before coincidence of classes. Every class has mean at least 1−4/M. Two shortest paths from opposite temporal endpoints to their common center differ from a straight hop by at most A elementary plaquettes. Move time first on each side and align the remaining spatial permutations. A is the two time positions counted from zero plus the inversion distance of those permutations. Each adjacent swap sweeps one fine square. The triangle inequality in L² for the product of phases gives mean cosine at least 1−4A²/M, also at least zero by Fourier positivity. Multiplying individual cosine means here would be invalid. [The checker](check.py) independently reconstructs the distances by breadth-first search from all identical temporal-first paths.

**Long tube.** Each Pₜ is supported in its time slab and within one fine step of the rail in each spatial coordinate. Time reflection exchanges the endpoints and conjugates its phase. By reflecting consecutive blocks and applying Cauchy with the vacuum, ⟨∏ Pₜ⟩ ≥ ⟨P₀⟩ᵀ for T a power of two. Spatial reflection about the midplane between the rails gives the two-leg expectation ≥ |⟨∏ Pₜ⟩|², including R=1 where the supports can touch the plane. These inequalities apply after taking the vacuum limit for the finite polynomials. Their lower bounds enter the original insertion because all omitted paths have nonnegative expectation. The total one-step gain after self runs tends to at least

    G = Σ_{k=1..4} binom(3,k−1) 2^(k−1) Σ_{a,b} max(0,1−4A(a,b)²/M)
        / [54·2^k (k!)² (d−c₀)] ,

where the denominator is inside the k sum and a,b run over permutations. The gain exceeds .02374196 or .03125071 respectively. The resulting work ceiling is −2 log G. Using just a prescribed straight hop without self runs gives only 10.2. Horizontal-end factors depend on R and do not enter the large-time rate.

## Force and the dressed threshold

Reflection through halves of Wilson rectangles gives W(R,T)²≤W(R,T−1) W(R,T+1), and the exchanged-axis inequality. The dyadic bound excludes zeros by iteration of the first inequality and W(R,0)=1. Thus the rate exists and V is concave on integer R. With V(0)=0 and V≥0 its increments cannot become negative. Their sum is bounded by the work ceiling. In particular 0≤F(R)≤V(R)/R and R F(R)→0. This rules out an area law for these screened unit sources. A constant self energy survives. The bounds still admit, for example, V(R)=1−1/(R+1) and V(R)=1−2⁻ᴿ. Thus they cannot transfer the Maxwell Coulomb normalization.

**Charged comparison.** Take a single G₁₁ insertion with any link dressing of modulus ≤1, including a straight static compensator. In the [parent loop erasure](../../LAW-0194/disk/README.md) there is now just one charged arc. Each retained switch site is visited once after chronological erasure. Unrestricted returns cost ≤1.01 per retained site. Conditional radial moments permit q=1.01(1/N+.00015)^(1/4) for N≥2. For N=1 Jensen on x²/(1−x) in the radial identity gives E[s²]≤.64, allowing q=.808. The absolute propagator is bounded by (Δ+.01(1−q))⁻¹. The zero spatial momentum sum has decay exponent 2 asinh(.1√(1−q)). With positive transfer any visible charged energy in this dressing class is at least that large. Conversely the straight compensated correlator contains all the one-leg P paths above with a positive coefficient, bounding its lowest visible energy above by −log G. This latter operator carries a static spectator. The estimate does not supply an upper bound on an isolated charge.

At N=256 a separated pair of such dynamical lines would therefore have edge at least .344848. The earlier neutral exclusion reaches 1.723 times 2 asinh(.1), below this lower bound. Even extending the entropy match leaves the shallow window. No equality of this edge with a screened static energy is supported.

## Proof status

[Lean](Force.lean) proves finite count truncation, doubling, slope telescoping and the column power bound used in the trace comparison. [Z3](smt.py) checks scalar steps. A joint polynomial triangle query timed out at eight seconds and was split into the verified weighted Cauchy identity and scalar implication. [Rational checking](check.py) verifies all proposed margins and the independent permutation sums. [Output](table.txt) columns are M, N, gain floor times 10⁸, one-leg energy ceiling times 10⁵, two-leg work lower times 10⁶ and charged lower times 10⁶. Run `bash replay.sh`. Fourier positivity, complex translation, insertion, reflection and transfer are analytical arguments outside Lean. The existence and symmetries of the required limit are assumptions. Lattice ticks and pitch are supplied and a background metric remains possible.
