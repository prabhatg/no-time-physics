# Does a narrow electrostatic tube explain the moving gap?

**Certified in the specified finite Hamiltonian.** The earlier mobile charges live on a line, but their field lives in a cube. The [LAW-0195 spectrum](../../LAW-0195/pole/README.md) used W=8 to set the pitch a=2π/W. Each transverse field period was aL. At a separation of 35 links the measured work slope in those cubes differs from the 3D Coulomb value by less than 0.3%. Reducing both transverse periods to 32 links at fixed axial period brings the slope within 0.5% of the one-dimensional prediction in all three boxes.

Even replacing the entire static axial Coulomb potential by its infinite-lattice value at minimum distance leaves the prior moving scores **above 1.039 and 1.030** at L=384 and 512 respectively. A rival that replaces only the static *work* curve and leaves coincidence fixed also fails 1%. These inequalities use no pair-size ansatz. They address a particular regulator change. Finite motion, transverse recoil and winding remain, and the infinite-volume score stays open.

[Initial design](plan.md) · [Bulk test](bulk.md) · [Exploratory sharpening](refinement.md) · [Lean](Green.lean) · [Z3](guard.py) · [Arb](verify.py) · [Results](check.log) · [Replay](replay.sh)

## Green polynomial and moving states

**Proved in Lean for cleared integer polynomial identities and finite weights, certified in Z3 for real polynomial identities.** For the zero-mean inverse of −∂² on a circle of length ℓ, away from the source G″=1/ℓ. Periodicity, continuity and the derivative jump −1 determine the nonconstant part. In the symmetric cell, zero mean gives

    G(x)=−|x|/2+x²/(2ℓ)+ℓ/12.

In the cell 0≤x≤ℓ, multiply by 12ℓ to obtain p=ℓ²−6x(ℓ−x). Its primitive x(ℓ−x)(ℓ−2x) vanishes at both ends. The centered second difference is 12b² in the interior and 12b²−12ℓb at the seam for step b. These are the identities primitiveStep, vanishing, curvature and seam. Converting the jump and interior polynomial into a distribution is the analytic argument above.

On L sites, g=(p(L,r)−1)/(12L) is the discrete inverse. The constant changes because the mean uses a site sum. Theorems source, background, periodic and zeroMean give the discrete Poisson equation with uniform subtraction and its normalization. The primitive h(L,n)=n(L−n)(L−2n+3) telescopes the discrete numerator. A periodic harmonic difference has constant first difference and hence is constant, fixed by zero mean.

Set c=e²/a, e²=1/8, transverse site counts M,M, ℓ=aL, x=ar at shortest separation r. The longitudinal electric energy follows from solving discrete Gauss with uniform compensation. The transverse-uniform term in the neutral work is

    c[g(L,0)−g(L,r)]/M² = σ(|x|−x²/ℓ),      σ=e²/[2(aM)²].

Relative to infinite axial length at fixed transverse size its expectation changes by −σ⟨x²⟩/ℓ. Theorems image, correction, signedCorrection and moving yield the sign and the factor 1/2 for equal total weights with second moment halved. Divide by positive normalization for rational probabilities, then extend by continuity. Tracing out the photons leaves such a position distribution in each momentum sector. For a conditional control put all rest probability at 35 and moving probability equally at 0 and 35. At L=M=384 the loss magnitudes are 1.72160 and 0.860801 in millionths of energy. These are fixed-state comparisons. Contraction was supplied for this control. A change of the eigenstate requires a new variational comparison.

## Transverse modes and measurable work

**Certified conditional on the Fourier reduction.** For a transverse momentum (i,j) other than zero, put

    u=4 sin²(πi/M)+4 sin²(πj/M),  D=√[u(u+4)],  q=2/(2+u+D).
    G_LM(r)=[g(L,r)+Σ (qʳ+q^(L−r))/(D(1−qᴸ))]/M².

Here q+1/q=2+u and 1/q−q=D. The decaying solution q^|r|/D gives unit source. Summing translates by L gives the periodic term above. The Z3 checks cover the decaying root, recurrence and source. For each nonzero mode the finite work minus infinite axial work, before the factor c/M², is

    −q^(L−r)(1−qʳ)² / [D(1−qᴸ)].

Thus every mode has the same image sign for the *fixed-width* comparison. Taking both transverse periods to infinity is a different change.

The external support reads the reversible electric work U(r)=c[G_LM(0)−G_LM(r)] from coincidence and the next step F=[U(r+1)−U(r)]/a. The support, spatial axes, pitch, periodic boundary and coupling are supplied. There is no elapsed time reading, clock phase or entropy inference. A metric supplying the same spatial records remains allowed.

**Certified force ratios at r=35.** Each displayed value below is rounded with absolute error under 0.001. Compare F to e²/[4πa²r(r+1)]. The reduced tube test instead divides by σ[1−(2r+1)/L].

| L | M=8 | 16 | 32 | 64 | 128 | M=L |
|---:|---:|---:|---:|---:|---:|---:|
|384|100.829|25.207|6.333|1.884|1.092|0.997|
|512|106.547|26.637|6.690|1.973|1.115|0.999|
|768|112.264|28.066|7.048|2.062|1.137|1.000|

At M=64 both tests fail. At M=128 only the shortest box passes the 3D test. This crossover is a prediction of the supplied Gauss operator. It does not derive confinement in the strong sector.

## Bulk subtraction and independent challenge to the score

**Certified with Arb under the stated integral representation.** Write z=6−2 cos t. Integrating the other two momenta in the infinite Green function gives

    G∞(r)=(2/π²)∫₀^π cos(rt) K(16/z²) dt/z,

where K takes the parameter m. For z>4 expand the transverse resolvent in powers of the square-lattice adjacency. Odd returns vanish and the 2n-step return count is binom(2n,n)² by counting opposite steps in each axis. This is exactly the series for 2K(16/z²)/π. Near t=0 write δ=√(1−16/z²)≥t/3 for t≤1 by sin(t/2)≥t/π. In K the integrand after reflection is bounded by min(1/δ,π/(2s)) on 0<s≤π/2. Therefore K≤(π/2)[1+log(1/δ)]. The omitted segment of length ε=2⁻⁴⁵ costs ≤ε[2+log(3/ε)]/(4π)<10⁻¹³, uniformly in r. [bulk.py](bulk.py) rejects analytic integration disks unless Re z>4. The finite sum bounds omitted q powers below 10⁻¹⁵ by their full coefficient times this cutoff, twice for the two directions.

Define d(r)=c[G∞(r)−G_LL(r)]. The following are **certified** for all 835 distinct (L,r) including coincidences and half periods. Units are 10⁻⁹ energy. Origin error is under one unit.

| L | lower | upper | d(0) |
|---:|---:|---:|---:|
|384|69127|93581|93580|
|512|51845|70186|70185|
|768|34563|46791|46790|

**Certified exploratory refinement after inspecting proposals.** For every nonzero separation in these cubes, with Q=c r²/(2L³),

    Q/4 < U∞(r)−U_LL(r) = d(0)−d(r) < Q/2.

This uses the unrounded Arb intervals. At one step cubic symmetry makes the six neighbors equal. The origin equation gives work c/6 in bulk and c(1−1/L³)/6 in the cube, hence exactly Q/3. A static shift of order 1/L in the independently charged reference can coexist with order 1/L³ in local work at fixed separation.

With the charged calibration retained, removing the self-energy change d(0)/2 per charge leaves a pair interaction change −d(r). Equivalently replace −cG_LL by −cG∞ on the same circle. The alternative shape-only test adds d(0)−d(r) to the neutral Hamiltonian, keeping both coincidence and the independent thresholds fixed by convention. That extra neutral constant is separately assumed. The two tests agree on all work differences. Neither calibrates a photon self energy. In every photon sector the change is diagonal in relative position. Its extrema bound the ground-energy change by the variational principle even when the minimizing state changes.

Take [the earlier spectral brackets](anchors.txt), independently of this LAW's new variational trials. The calibrated rest threshold t≤2 and neutral energy 0<e<t imply √(t²+4)−√(e²+4)≤(t−e)/√2 by rationalizing. For each subtraction bound the moving gap below and the rest gap above using opposite shift extrema. [Z3 results](guard.log) exclude a score ≤1.039 and ≤1.030 for the full replacement and ≤1.022 and ≤1.017 for shape alone at L=384 and 512 respectively. These are lower limits on the score of a spectral bottom. They give no peak uniqueness result.

### Can a rival keep the same work records?

**Certified exploratory adversarial test.** Add a common neutral energy penalty C to the shape-only Hamiltonian at every separation and momentum, retaining the same charge edges. This preserves *all* support work differences. Assuming a positive rest neutral energy and positive gaps, it changes both gaps by −C. The final Z3 checks force C>0.000064 at L=384 and C>0.000038 at L=512 if this intervention is to reach the 1% band. Indeed the moving target never exceeds the rest gap divided by √2. The full static subtraction takes C=−d(0), on the excluded side. The bounds are necessary only. A freely fitted positive penalty would introduce a new scale coupling the two charges even at large separation. An absolute pair creation measurement relative to independently dressed charges distinguishes that rival from a mere work calibration.

## Replay and evidence

Run `bash replay.sh` here. Tested with Lean 4.19.0, python-flint 0.9.0, Z3 4.15.4, NumPy 2.3.5 and SciPy 1.17.0. [Numerical proposals](propose.py) use an axial inverse FFT and SciPy quadrature. Independent Arb verification uses transverse decay and ball integration. The replay also rejects a falsified zero force. A direct integral enclosing the singular endpoint was inconclusive during development. The analytic tail bound above replaces it.

* [boxes.txt](boxes.txt) gives L, M, then cG(0), U(1), U(35), infinite axial U(35) at the same M, F(1+floor(√(L/2))) and F(35), each within one tick of 10⁻¹².
* [shifts.txt](shifts.txt) gives L, r and d(r) within one tick of 10⁻⁹.
* [check.log](check.log) gives L, M, regime, two force ratios in tube then Coulomb order, rest and moving quadratic loss controls, plus the cubic shift bounds. [Green.log](Green.log) lists Lean theorem dependencies. Source certificates for the inherited anchors remain in LAW-0195.
