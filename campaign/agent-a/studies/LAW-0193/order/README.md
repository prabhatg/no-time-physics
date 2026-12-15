# An exact test on the long modes

**Certified finite exclusion.** On the eight fixed histories and four smearings, the proposed Hermitian current fails exact conservation even after compression to **any 20-dimensional invariant subspace of the commutator**. This includes ten leading pairs. No eigenvector estimation enters this test. The result holds at zero field and, using a stated transcendence theorem, at the specified field 1.3. Exact failure does not bound its size away from zero under refinement.

[Design](plan.md) · [Leakage extension](extension.md) · [Subspace extension](krylov.md) · [Exact checks](verify.log) · [Numerical spectrum](probe.csv) · [Replay](replay.sh)

## One inverse

Test [B's #420 suggestion](https://github.com/prabhatg/no-time-physics/pull/420). Use LAW-0192's fixed-size replicate zero in 4D and the same sampler in 2D. Earlier events index rows. Integer light cones at seven decimals agree with the original ordering. For i≺j let n be the number of intervening events. Set Bᵢᵢ=−1 and

    Bᵢⱼ = zᵢⱼ ε Σₖ cₖ binom(n,k) εᵏ(1−ε)ⁿ⁻ᵏ

on comparable pairs ordered forward, with all other entries zero. The sum only includes k≤n. Take c=(2,−4,2) for the normalized 2D Sorkin operator and c=(1,−9,16,−8) for the 4D Benincasa–Dowker operator. This is the conditional binomial average of the local layers at thinning probability ε, with inclusion of the other endpoint. B's 2D matrix is transposed and scaled by 2ερ before gauging. Multiplying B by a common real factor merely changes units for G. Use ε=1,.30,.10,.03. The link transporter z is the arithmetic mean of products along all saturated paths. The cover angle is f(tᵢxⱼ−tⱼxᵢ)/2. Endpoint shifts telescope, giving unitary similarity. Also test an exact minus sign on a single interior cover, with all others positive.

Set G=B⁻¹, K=i(G−G†), D=(B+B†)/2. This identifies the Hermitian hopping directly with the Hermitian part of the retarded equation. Other quadratic actions are possible. A scalar diagonal correction at any site leaves [Pᵥ,D] unchanged, Pᵥ the site projector. The current obtained by varying D on links has divergence proportional to this commutator. Each path contributes its signed transport, hence all intermediate incidences cancel. The operator Ward test asks if K[Pᵥ,D]K vanishes in the source-free region. This is stronger than vanishing mean divergence.

**Certified transport and loops.** Every strict interior has a cycle of covers, even the 4D 128 sample, whose cycle is not a directed diamond. A strict interior vertex has both a predecessor and a successor. [Verified indices](verify.log) list each cycle with closure implicit. Every cover has Kᵢⱼ=−iBᵢⱼ and Dᵢⱼ=Bᵢⱼ/2. Thus for every 0<ε≤1 there is interior propagation and a nonzero product of Hermitian hoppings on the cycle. The sign flip changes its holonomy. The [integer areas](guards.log) are also nonzero for the projected field, so 1.3 gives nontrivial holonomy. A closed observable and a Hermitian matrix alone do not pass the Ward test.

## Leakage has extensive support on these samples

Write E₋=DG−I=(B†G−I)/2 and E₊=DG†−I=(BG†−I)/2. Then DK=i(E₋−E₊). These are the two residuals a reservoir would have to absorb under this prescription. For restriction R to the strict interior, rank(RDK)≥rank(RD)+rank(K)−N by rank-nullity. Furthermore B†KB=i(B†−B). The [separate checker](verify.py) lower bounds both ranks modulo 2,000,003. The bounds below hold for each of the four ε and both rational link assignments. The RDK bound prices the minimum total rank of two additive corrections for this D, without varying the diagonal. It need not persist after a mass shift.

| d | N | Interior | rank K at least | rank RDK at least | Upper limit on dimension passing the invariant-subspace Ward test at zero field |
|---:|---:|---:|---:|---:|---:|
|2|128|121|126|119|3|
|2|256|241|256|241|1|
|2|512|501|510|499|3|
|2|1024|1010|1022|1008|3|
|4|128|37|114|23|15|
|4|256|117|240|101|17|
|4|512|329|498|315|15|
|4|1024|748|1010|734|15|

The checker additionally applies G−Gᵀ and 2D(G−Gᵀ) to four fixed integer columns. At **every** strict interior v a two-column minor between the two resulting rows is nonzero, rejecting the wedge test even with diagonal shifts. These four probes are unrestricted, so this step alone does not say where in the spectrum conservation fails. No exterior-only current can cancel the resulting site divergences while having zero incidence throughout the interior.

## A spectral witness without solving for the eigenvectors

**Certified from exact rank with an analytical spectral reduction.** Take A=−iK and C=[Pᵥ,D] at the middle strict interior event in index order. Define the N×N Hankel matrix

    Hᵢⱼ = Tr(C A^(1+i+j)),    0 ≤ i,j < N.

For a unit eigenvector u of K of eigenvalue λ, its contribution is (u†Cu)(−iλ)^(1+i+j), of rank at most one as a matrix in i,j. Suppose a K-invariant subspace of dimension m satisfies the compressed identity for K C K. Choose an orthonormal eigenbasis adapted to this subspace, possible because K is Hermitian. Each of its m basis vectors has λ² u†Cu=0, so it contributes nothing, even for λ=0. Consequently rank H≤N−m. No assumption about multiplicities is needed. A spectral truncation made by retaining K's eigenvectors and eigenvalues gives exactly this compression. [Lean](Dark.lean) proves the cleared moment, separability and dimension arithmetic. [Z3](guards.py) checks the scalar implications. The spectral theorem and rank arguments are analytical inputs.

At zero field, A is real skew and D real symmetric. Even powers give zero trace with C. For odd powers, Tr(C A^(2r+1))=eᵥᵀ(2D) A^(2r+1)eᵥ. Reordering H by parity gives two blocks, one the scalar moment matrix of size N/2 and the other its one-step shift. If the first has rank h, the second has rank at least h−1 by deleting a row. Thus rank H≥2h−1. [Proposer](build.py) computes the moment digest by repeated A² action. [Verifier](krylov.py) reconstructs the inverse by block solves, checks BG=I and uses the independently generated moments (−1)^r (A^r 2D eᵥ)ᵀ(A^(r+1)eᵥ). Their digest must match, and FLINT computes h from the reconstructed integers. The last column above is **an upper bound**, N−2h+1. The single-cover sign flip is tested for full-space wedges and leakage, without a mode claim there.

**Analytical field extension.** At rational coordinates, all cover phases are powers of a single z=exp(if/(2·10¹⁴)). With rational ε and integer path counts, the entries of B,G,K,D and the moments are Laurent polynomials in z with algebraic coefficients. Inversion uses a terminating series because B+I is strictly triangular. The same is true of every relevant minor. A nonzero minor at z=1 is a nonzero Laurent polynomial, hence it cannot vanish at the transcendental z produced by any nonzero algebraic f, by the [Hermite–Lindemann theorem](https://encyclopediaofmath.org/wiki/Lindemann_theorem). This extends the zero-field rank lower bounds and full and compressed Ward exclusions to f=1.3. It gives no quantitative minimum leakage. For fixed field zero or 1.3, each witness minor is also polynomial in ε, nonzero at the tested values. Any exact successes in ε can therefore be at most isolated roots. The tests exclude no smearing interval on the basis of an approximation tolerance.

The prime is checked by trial division. Path denominators must all survive reduction. A first candidate prime 1,000,003 failed that check in 2D at 1024 and was discarded. The integer dot products implemented using binary64 are exact, with absolute sums bounded by 2·1024·2,000,003² < 2^53. These products use no division. Values are reduced modulo the prime after each product. The proposal alone cannot establish any rank.

## Numerical size and a false improvement

[Scan](probe.py) · [All 128 comparisons](probe.csv) · [Gate counts](compare.log). For reference, the underlying operators are described by [Benincasa and Dowker](https://arxiv.org/abs/1001.2725). This application takes their inverse and then truncates on eigenvalue modulus, without assuming a wavelength theorem for these vectors. The [earlier B test](https://github.com/prabhatg/no-time-physics/blob/592cd5fc882629720d542f574f82d60a0e8a1593/campaign/agent-b/drafts/review-2026-12-14/pr419/modes_b.py) used a different sample, the relation kernel, ten individual representatives, and a random vector estimate. This is a new comparison. In the CSV, old uses the relation kernel in 2D or cover in 4D up to common scale, same uses B⁻¹. U holds the twenty largest-modulus eigenvectors of K. Only at zero field do we assume ± pairing.

Write S for the central window |t−1|+‖x‖≤.6. The low score is ‖SDU‖F/√20 divided by the exact isotropic rms baseline ‖SD‖F/√N. Random independently flips off-diagonal signs of D by unordered pairs, keeping U and all entry magnitudes. Delta replaces U/√20 by K/‖K‖F, so this is a norm-weighted column test. AllInner replaces S by R. Fit first minimizes each row residual over an independent real diagonal shift while leaving the denominator fixed. The wedge column measures ‖X−X†‖F/(2‖X‖F) over interior rows, Xᵥ=(Uᵥ)†(DU)ᵥ. This tests the unweighted modal projection of [Pᵥ,D] without rescaling by eigenvalues. InteriorDK2 and centralDK2 divide the corresponding squared Frobenius norms by the global ‖DK‖F². Span and cutoffRatio compare mode 20 to 1 and mode 21 to 20 by modulus.

| d | N | ε=.03 same low | Random | Delta | AllInner | Fit | InteriorDK2 |
|---:|---:|---:|---:|---:|---:|---:|---:|
|2|128|.936|.999|.599|.922|.249|.923|
|2|256|.857|1.035|.481|.833|.341|.909|
|2|512|.624|1.007|.418|.633|.360|.963|
|2|1024|.377|1.020|.357|.397|.303|.966|
|4|128|1.066|1.050|1.183|.982|.087|.274|
|4|256|1.103|1.059|1.123|.995|.154|.449|
|4|512|1.222|1.097|1.205|1.029|.306|.610|
|4|1024|1.448|1.226|1.197|1.092|.490|.680|

These zero-field diagnostics have one history per cell. With the same inverse, 8 of 16 central scores fall below .5 in 2D at each field, 0 of 16 in 4D at each field. The 2D ε=.03 improvement survives the change of inverse in this narrow sense. Neither a density limit nor approximate current conservation follows. On the local 2D 1024 sample the low score .196 nearly matches the random .208. Only .00000724 of the modal mass is in the central window, ‖G‖F exceeds 10²⁰, and AllInner is .789. Selection by the center alone can reward a boundary mode. The reported inverseBackward is ‖BG−I‖F/‖G‖F. It is no guarantee of small forward error, especially here.

**Emergence.** Interval counts and ε suffice to set the relative range in events. The density ρ needed to read (ερ)^(−1/d) as a length and the sample center are external. There is no universal ε selected by this gate and no autonomous clock. A background metric with identical records survives. A next falsifier is the residual on a fixed physical band with nonvanishing central occupation and explicit interior exchange.

Run **bash replay.sh** using the parent environment. All exact acceptance tests run independently of the numerical spectral diagnostics. The latter allow floating variation using [the comparator](compare.py).
