# LAW-0197 · Does a bulk charge survive removal of its wall?

**Certified finite bounds under the transfer and contour reductions below.** In the [compact face disk](../../LAW-0196/compact/README.md) at N=256, m=.1, g>0, set the conducting faces at coarse sup distance R from the source. Let C(T) be the two-point function of one matter component times a spatial gauge dressing. Take T≥2 coarse steps and send the walls away first. For a positive superposition of n spatial integer strings,

    |C(T)| / C(0) ≤ 2 n exp(−2 δ (R−1)) .

| Plaquette mean | Wilson cap B | Certified δ | Required exponential rate of n for persistent overlap |
|---|---:|---:|---:|
|15/16|9|.002052171|at least .004104342|
|31/32|17|.001714442|at least .003428884|

Thus polynomially many paths lose **all weight in every fixed bounded energy interval**. A new spread-out dressing has uniformly bounded squared mean flux below 4 but still fails. The normalization and order of limits matter. The [prior wall upper bound](../../LAW-0196/compact/README.md) takes large time first. Its finite upper edge survives that procedure. Neither result bounds the isolated bulk charge from above.

A second challenge tests what static measurements alone identify. **Certified finite example, analytical construction for any window.** Two compact, gauge-invariant, site-reflection-positive link laws agree on *every* local observation in a prescribed finite window, including work and odd field observations. One has a nonzero limiting R²F, the other zero. These rivals match the static calibrations and prior bounds. They are outside the fixed disk action. The asymptotic force of that action remains open.

[Design](plan.md) · [Lean](Cuts.lean) · [SMT](guards.py) · [Witnesses](witness.txt) · [Exact verifier](check.py) · [Replay](replay.sh)

## 1. The shell obstruction

Keep the [LAW-0195 line tilt](../../LAW-0195/force/README.md) and [LAW-0196 conducting box](../../LAW-0196/compact/README.md). Interior links are compact U(1) with Wilson weight exp(b cos f) on each fine square, b≤B. The two-flavor matter precision H has diagonal blocks 1.51 I−K and switch moduli below .01. Its Gaussian integral contributes det(H)^(−256). Corner sites are every second fine site. Retain incident faces as in the killed construction. Pin links tangent to the conducting spatial boundary and fix gauge transformations there. Use a stationary positive-transfer limit in time at each spatial size. The two matched b values are constrained by the **bulk** means, without requiring those means at the wall. Durations and lengths are supplied lattice units.

At each time the spatial dressing D transforms oppositely to the field at the origin, relative to this boundary. First let D be a finite Fourier sum of link characters with complex coefficients c_k. A character has integer edge labels k. The gauge constraint forces unit divergence up to orientation at the insertion and zero at every other interior vertex for each nonzero term. In particular, for r=1,…,R−1 a link carrying at least one unit of outward flux crosses from the fine cube of radius 2r to radius 2r+1. Select one such link per shell. The links chosen for different terms may differ.

For each character pair in the two-point function, translate each selected link phase by an imaginary amount of magnitude h, with sign chosen separately to damp that character. Use both time slices. The inserted characters gain at most exp(−hL) where L=2(R−1). Every fine plaquette meets at most one selected link, since its spatial sup-radius range is at most one. A K route goes from a corner to a center and back to a corner. Its sup-radius range is at most two. Two distinct cuts would require a range of at least three. The two slices are separated by at least four fine time steps. A repeated crossing on the same route cancels. These facts also hold for bent paths and higher windings.

Put v=cosh h−1. At most 6L Wilson terms change their real exponent by at most Bv each. For shifted H, the change E in its Hermitian part is bounded entrywise by vQ. Here Q is the positive-entry majorant formed by counting the K routes containing selected links, with multiplicity, in each flavor. We only require nonnegative entries. Two uniform bounds suffice:

    max row sum of G* Q < 9 ,
    sum of all entries of Q ≤ 4 c L,     c=5/27.

G* is the flat inverse with maximal positive switches. It dominates the absolute unshifted inverse G. Its row summed over target flavors at a given site is the massless killed inverse, bounded above by the infinite flat one. This follows by the absolute walk series in a finite killed box.

### Counting and transience

A k-dimensional face route has weight 1/[54·2^k (k!)²] and 2^k k! choices for the returning half. A link with t odd spectator coordinates is traversed at half-step t+1 by every outgoing half that uses it. Count the 2^t possible corners for its odd spectators, the choice and signs of the remaining active axes, and the orders before and after that step. The outgoing mass is

    Σ_{k=t+1..4} binom(3−t,k−1−t) 2^(k−1) t!(k−1−t)! / (54 k!).

For t=0,1,2,3 this gives 5/27, 1/18, 1/27, 1/27. [The checker](check.py) instead enumerates all signed ordered half routes modulo coarse translations, checking all 64 direction and parity classes. Each selected link costs at most 2c per flavor including the returning half.

For the G* Q row bound, take the one-axis walk (1,4,1)/6 and j-step probabilities p_j(x) with maximum p_j(0). For each link crossing in axis i and sign ε, *both* endpoint corners of any counted route have axial coordinate εr or ε(r+1) in coarse units. Its contribution to the row at x is bounded using the product walk for G*. For a fixed j, keep the factor in axis i and bound the three others by p_j(0)³. Sum over possible r and signs. The two families εr and ε(r+1) each have distinct coordinates, so the two axial sums together cost at most two. Overcount by including all three axis choices and both time slices. The result is at most

    2c · 2 · 3 · 2 · (2/3) Σ_{j≥0} p_j(0)³ < 9.

The flavor count is already included in the row of G*. The [return induction](../../LAW-0194/disk/README.md) gives p_j(0)²≤1/(2j) for j≥1. The checker uses Σ j^(−3/2)≤3 and the same induction also gives G* entries ≤(2/3)(1+2/4)=1.

### Tilt and normalization

Spectral radius comparison with vG*Q gives ||H^(−1/2) E H^(−1/2)||≤9v. Thus along the entire homotopy to the tilt, real part in the sense of forms stays ≥(1−9v)H. The normalized inverse has norm at most 1/(1−9v) by Cauchy. The diagonal bound on G therefore bounds the shifted propagator between the inserted sites by this same constant. Analyticity follows from invertibility throughout the homotopy.

The absolute shifted determinant is at least the determinant of its Hermitian part, by factoring that part and diagonalizing the remaining skew term. To bound the log change expand in GE. The j-th absolute trace for j≥1 is at most

    v^j Tr[(G*Q)^j] ≤ v^j 9^(j−1) 4cL.

Indeed each column maximum of G*Q is at most that column sum of Q. Successive powers increase the maxima by factors at most 9. Summing the diagonal bounds gives the displayed estimate. Integrating on the shifted contour and dividing by the original positive normalization gives a bound on the two-character kernel,

    exp(−L [h−6Bv−256·4c v/(1−9v)]) / (1−9v).

Choose h=1/(6B+256·4c). With v≤h²/[2(1−h²/12)], the bracket strictly exceeds the tabulated δ. No determinant expansion at infinite depth was used.

Write Z=E|D|² in the gauge and disk marginal. At equal time, G_xx≥1/H_xx≥1/1.51, since K has nonnegative diagonal. Consequently

    |C(T)| / C(0) ≤ 2 exp(−2δ(R−1)) · (Σ |c_k|)² / Z .

This holds for absolutely summable coefficients with Z>0 by uniform approximation. For positive coefficients, all cross terms in Z have nonnegative expectation by the positive Fourier expansion of the closed-walk weight followed by Haar integration, also with pinned links. Thus Z≥Σ c_k² and the ratio of norms is at most n. For signed coefficients the norm ratio is the relevant cost.

By transfer positivity the spectral measure normalized by C(0) has weight below any fixed E at most exp(2E) C(2)/C(0). If the normalized source retains weight uniformly as R grows, the norm ratio must grow at least as exp(2δ(R−1)) up to a positive constant. Exponential growth is only a necessary condition. A vanishing overlap cannot exclude a low state outside this source class. The [prior bound](../../LAW-0196/compact/README.md) .194267 on a visible charged line, the independent pair floor .388534 and the shallow-pole window remain in force under their original hypotheses.

## 2. A spread-out integer dressing

**Proved finite algebra and certified examples.** A finite-energy Coulomb flow is a tempting guide to such a probe. Start at the origin in the positive octant. At coarse vertex x with n=x₁+x₂+x₃ choose outgoing direction i with probability (xᵢ+1)/(n+3). Stop at the first point with one coordinate R. The unabsorbed distribution on the full n-simplex is uniform with weight 2/[(n+1)(n+2)] per vertex. The incoming weights add to this value because the numerators xᵢ sum to n. Stopping removes only paths that cannot reach an interior vertex again.

Each directed coarse edge is two serial fine links. On each layer the edge weights sum to at most one and each is at most the uniform vertex probability. Twice their sum of squares is bounded by

    4/[(n+1)(n+2)] = 4/(n+1)−4/(n+2).

The total squared **mean** fine-link flow is below 4 independently of depth. Exponentiating fractional link coefficients directly would violate compact periodicity. Instead decompose the mean into a positive weighted sum of integer paths. Pick any residual positive path to the wall and subtract its smallest edge weight from each link along it. Interior conservation and acyclicity ensure that the process can continue until all flow is exhausted. Each subtraction deletes an occupied coarse edge. Thus at most 3R³ paths suffice. Form D by adding these path characters with their positive weights.

The exact construction with lexicographic path choices at R=4,8,16 uses 127, 1013 and 8171 paths. At R=16 the squared mean flow is below 1.421315. Nevertheless the corresponding bulk-first normalized charged correlator tends to zero at every T≥2. Even the conservative bound is below .01 at R=10,000 for either calibration. The squared mean alone cannot predict charged visibility. A full distribution over exponentially many paths or a non-polynomial phase prescription requires a separate norm analysis.

## 3. A finite-window obstruction to identifying the force

**Analytical construction with an exact finite certificate.** The following controls test the information content of static measurements, independent of the shell obstruction. They are different microscopic laws. They do not claim Gaussianity of the disk or preserve its specified matter determinant.

On the infinite fine lattice put independent centered real Gaussian fields on the four positive link orientations. For parallel links of direction i and starting points x,y use covariance

    K · 1{xᵢ=yᵢ} f(Σ_{j≠i}|xⱼ−yⱼ|),
    f(n) = ∫₀¹ t^n dν(t),       K=−log(1−1/M).

Here ν is a probability measure supported in (0,1) with mean 1/2. Wrap the fields to phases and apply independent Haar gauge rotations at all sites. For fixed t each factor t^|x−y| is the covariance of a unit-variance stationary autoregression with innovation variance 1−t². Products, direct sums and positive mixtures therefore give positive covariance. The wrapped law is gauge invariant and symmetric under coordinate permutations, translations, reflections and conjugation.

For reflection in a site plane the cross covariance on tangential links is a positive mixture of products with the normal factor t^(a+b) for depths a,b≥0. The other factors are positive covariance matrices. A normal link on one half has vanishing cross covariance with any reflected normal link because the axial start indices differ. This proves Gaussian site-reflection positivity. For example, the reflected kernel of exponentials factors into positive diagonal factors and the entrywise exponential of a positive Gram matrix, positive by the power series and Schur products. Trigonometric polynomials and independent site rotations preserve this property. This argument uses halves with no cut link included in both. Coarse transfer planes and their fine midplanes are site planes.

For a rectangle with fine sides r,s, the two parallel rails have independent increments along their axis. Evaluating the characteristic function gives

    W(r,s)=exp{−K [s(1−f(r))+r(1−f(s))]} .

The elementary square has mean exp(−K). For parallel fine squares separated by r along a third axis the circulation covariance is 4K[f(r)−f(r+1)]. The sine response equals exp(−2K) times the hyperbolic sine of that covariance, strictly positive at each finite r. The coarse work and force are

    V(R)=2K[1−f(2R)],     F(R)=V(R+1)−V(R).

Both controls below have the same saturated work 2K, zero asymptotic string tension, decreasing positive increments and the static cost bounds of [LAW-0195](../../LAW-0195/force/README.md). Those bounds alone cannot distinguish the two tails.

### Two laws for any finite window

Choose ν uniform for the first law. Then f(n)=1/(n+1) and R²F(R)→K. For the second use the compression A of multiplication by t to polynomials of degree below m in the uniform inner product. The spectrum is strictly inside (0,1) by the integrals of t and 1−t against every nonzero squared polynomial. Take ν to be the spectral measure of the constant 1 for A. It has finite support and R²F(R)→0. For k≤m−1 one has A^k 1=t^k. Inner products reproduce moments up to 2m−2 and inserting one more A reproduces the moment 2m−1. The next discrepancy is exactly the squared norm of the monic degree-m orthogonal polynomial P_m, since A^m 1 projects t^m off that polynomial.

Thus the two **full probability laws on links in a window** coincide whenever every same-orientation pair with equal axial start index has transverse Manhattan separation ≤2m−1. Gaussian covariance fixes all such joint laws, and the Haar rotations can have the same distribution. Taking m large enough matches any preselected finite experiment within this family. This is an existence result about ambiguous data. It does not imply that arbitrary measured data can be matched.

### A longer reading

For m=8, [the checker](check.py) verifies exact positivity of the shifted 8×8 Hilbert moment form and of .99 times the original minus the shifted form. This puts all compressed eigenvalues below .99. Polynomial reduction modulo the independently proposed P₈ verifies all moments through 15 and the first discrepancy

    f_uniform(16)−f_discrete(16)=1/2,815,827,300 .

The absolute log difference of W(16,1) exceeds 10⁻¹¹ but is tiny. Instead measure D(R)=R[V(2R)−V(R)] on the same calibrated law. In units of K the uniform answer is 4R²/[(2R+1)(4R+1)]. The discrete answer is at most 2R·.99^(2R). At R=1024 the first exceeds .499 and the second is below .00001. This comparison separates the specified controls with a much greater margin. Choosing a larger m can postpone the separation. Neither a positive local odd response nor a finite list of static readings by itself supplies a universal criterion for a nonzero Coulomb tail.

## Scope of verification

**Proved in Lean** are the shell flux induction, existence of a crossing, separation, power and column reductions, sparse deletion count, energy telescoping and leading-moment signal implication. **Certified** by Z3 and a separate exact rational checker are the scalar inequalities, all link classes, the two tilt margins, the finite flow decompositions and the moment and shell comparisons. [Run](replay.sh) with Python, Z3 and Lean 4.19. The replay rejects a one-tick rate inflation and a perturbed moment polynomial. The operator, contour, transfer, Gaussian and limiting arguments are analytical reductions outside the provers. No noisy data or numerical fit enter these results. The isolated bulk upper edge, asymptotic force coefficient of the fixed disk, dynamical clock and ruler, and nuclear spectrum remain open. A fundamental metric with the same records remains allowed.
