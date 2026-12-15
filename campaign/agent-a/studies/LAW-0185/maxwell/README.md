# Maxwell on two-path diamonds

**The positive action fails a necessary Lorentzian field test.** A specially signed action does substantially better on paper. It gives the Maxwell quadratic form for constant fields in the continuum Poisson **mean**. Even that construction fails in mean square. A family with a smearing range that grows with density remains open.

[Design](design.md) · [Boost and wave](wave.md) · [Samples](score.log) · [Continuum calculation](moments.log) · [Variance proof](#why-a-fixed-signed-stencil-still-fails) · [Affine stress test](affine.log)

## Insert a field before asking for a cone

For each oriented edge evaluate the line integral of a background one-form on its straight chord. For constant F use Aⱼ(x)=Σᵢ xᵢ Fᵢⱼ/2. This is a hidden evaluator using supplied coordinates and Minkowski signature. The candidate sees edge phases and interval counts. Curl around x→a→y and back along x→b→y cancels any vertex gradient. Its linear flux is the contraction of F with

$$
Y\wedge X,\qquad Y=(a-b)/2,\quad X=y-x .
$$

Write E for the three 0i area components and B for the three cyclic spatial ones. In the rest frame of X the area is purely electric. In every frame E·B=0 and

$$
X_0^2(|E|^2-|B|^2)=X^2|E|^2+(\mathbf X\cdot E)^2,
$$

where X² is the positive timelike norm. For the action Σ wₙ(1−cos curl), the real flat Hessian on these probes is the sum of outer products of the six areas times wₙ. Any positive choice gives a positive semidefinite matrix. No overall scalar can turn its nonzero limit into the Lorentz Maxwell matrix diag(I₃,−I₃). Even a change of basis or a positive Schur complement cannot provide the missing signs. More generally, any real positive semidefinite quadratic coupling between different loops has the same obstruction. A null probe, with equal electric and magnetic amplitudes, should have zero Maxwell action. Nonzero electric response plus positivity also precludes invariance under both opposite transverse boosts. Take a probe in the 02 plane and mix in the 12 component with coefficients 5/4 and ±3/4. Averaging the two boosted readings cancels the cross term, leaving at least 25/16 times the original signal.

This result addresses a *direct real Lorentzian action*. A positive Gibbs weight could represent a Euclidean object. It would require an additional reconstruction of physical time, reflection positivity and analytic continuation. Gauge invariance and a Lorentz-symmetric sprinkling law alone give none of these steps. The finite sampling diamond has a preferred tip frame. Failure of the sign test alone does not exclude emergence through a different quantum state or reconstruction.

## Direct trials

[Raw responses](responses.dat) use the common order and the complete loops of common.diamonds. The first columns give dimension, ensemble, requested count, repetition, kernel, realized vertices, links, loops and weight sum. The 4D fields then give the E and B block traces divided by three, 02, its boosted value, the null-wave Hessian, E+B and its portion at X₀>.5. The null wave uses A₂=sin[π(t−x₁)]/π with exact chord integrals. The 2D rows have only one field component and its long portion. No overall fitting is used in the positive trials. n=2 alone and .75^(n−2) both have β=1. Report ratios of sums.

| N Poisson 4D | Kernel | Electric | Magnetic / electric | Boost ratio | Null / electric | Long fraction |
|---:|---|---:|---:|---:|---:|---:|
|128|n=2|.246|.218|1.703|.489|.999|
|512|n=2|1.731|.377|1.783|.539|.980|
|2048|n=2|8.395|.537|1.866|.616|.874|
|128|smeared|2.548|.152|1.676|.450|1.000|
|512|smeared|32.432|.255|1.713|.490|.998|
|2048|smeared|195.950|.405|1.795|.557|.967|
|Local Maxwell|normalized|volume|−1|1|0|local|

In 2D there is no independent magnetic component or transverse photon. At N=2048 the electric response is .00671 vs .04046 and the long fractions .095 and .110. Even a scalar rescaling there cannot establish a photon dispersion. Fixed-count controls are in [score.log](score.log).

## A signed counterproposal in four dimensions

In a unit-duration rest diamond place n independent uniform interior points. Let Cₙ be the expected sum over qualifying unordered pairs of their squared Euclidean spatial separation divided by four. Each member must be incomparable with every other interior point, including its mate. Thus both two-step paths are covers. Cₙ is finite and strictly positive for n≥2. This is a continuum geometric input to a universal count table. Given n and proper duration τ, the conditional sum of rest electric variances is τ⁴Cₙ with one third per component by rotations. Boost the endpoint displacement to (τ cosh η, τ sinh η times a uniform unit vector). For the two block traces per component the difference stays τ⁴Cₙ/3 and the sum acquires a factor 1+4 sinh²η/3.

Let T=2, c=π/24, V=cT⁴, ρ=N/V, s=τ/T. For fixed future separation X, the volume of allowed earlier endpoints is the interval from the bottom tip up to the top tip minus X, hence cT⁴(1−2s cosh η+s²)² with 0≤η≤−ln s. The displacement measure is 4π τ³ sinh²η dτ dη. The ordered-pair expectation follows by summing the Poisson series after marking two distinct points. Set pₙ=exp(−Ns⁴)(Ns⁴)ⁿ/n!. Define J₀ by integrating sinh²η(1−2s cosh η+s²)² in η over that range and J₁ by adding the above sum factor inside the integral. Then

$$
\mathbb E(H_E\mp H_B)=32 T^4 N^2\sum_n C_n w_n\int_0^1 s^7 p_n J_{0,1}(s)\,ds.
$$

Use J₀ for minus and J₁ for plus. For fixed count replace N² by N(N−1) and pₙ by the binomial mass for N−2 points with success probability s⁴. The exact Laurent-log formulas are checked by [symbolic integration](algebra.py) after changing variable to exp η. Their small-s terms are

$$
J_0=\frac{s^{-2}}{48}+\frac{7}{12}+\tfrac12\ln s+O(s^2|\ln s|),\quad
J_1=\frac{s^{-4}}{720}-\frac{s^{-2}}{80}+\frac1{16}+O(s^2|\ln s|).
$$

For fixed n the integral with J replaced by sᵖ and including N² equals Γ(n+2+p/4) N^(−p/4)/(4 n!) up to the exponentially small upper tail. Differentiate in p for log s. This explains why for a nonnegative finite stencil H_B/H_E can approach +1 while the leading signal comes from highly boosted intervals. Equality of magnitudes alone would be misleading.

Set wₙ=2c aₙ/Cₙ for n=2,3,4,5 and zero otherwise. The unique a=(−28,96,−108,40) kills the three moments of 1, Γ(n+3/2)/n!, n+1 and gives unit moment of (n+1) times harmonic number Hₙ₊₁. Thus the only constant term left is the digamma term from the log in J₀ (Euler's constant cancels). The limiting difference is 2V and sum zero. Rotation and parity remove the off-diagonal entries in expectation. This proves the constant-field mean match. The real compact statistical weight would still be integrable on a finite graph, but the flat configuration need not be a stable minimum.

| N | Exact signed mean H_E/V | H_B/V |
|---:|---:|---:|
|128|−.02193|−.11344|
|512|.13009|−.27610|
|2048|.34278|−.46427|
|10⁶|.91472|−.93173|
|10⁸|.98704|−.98963|

These are integrals, not giant samples. The numerical stencil estimates Cₙ from 64 independent batches of 32,768 marked pairs, using the fraction isolated among the other n−2 points and multiplying by the pair count. Its [weights](score.log) are approximately −150.92, 200.17, −129.07, 32.54. Even the tiny errors of these estimates spoil the cancellations at high density. Linearized calibration uncertainty at 2048 is .54 and .26 on the two expected coefficients. On 24 independent order samples with those weights the coefficients are 4.41 ± 9.79 and 3.09 ± 5.82 (standard errors of the means conditional on that calibration). Trial standard deviations are 47.98 and 28.50. Zero trials meet both 10% targets. The problem survives even *exact* calibration, as follows.

## Why a fixed signed stencil still fails

Here is a lower bound for the 4D **Poisson** variance. Take any fixed finite weights, some wₙ≠0 for n≥2. Let H be the single electric 02 Hessian, with fixed T=2 and no density normalization. We show Var H ≥ c₀ √N for all sufficiently large N with c₀>0 depending on the stencil. The argument uses the finite sampling boundary. It does not address special boundary subtractions, growing layer support, normalized ratios or the fixed-count case. It rules out mean-square convergence. A statement about convergence in probability would need more control of tails.

**Pair score.** Insert two ordered test points x≺y and write K(x,y) for the expectation of the double difference H(ω+x+y)−H(ω+x)−H(ω+y)+H(ω). In units with intensity measure μ=ρ dx take a region R of such pairs. Form Z by counting ordered pairs in R, subtracting for each sampled point the two one-endpoint integrals of the indicator against μ, then adding μ²(R). Marking one or two samples in the Poisson series gives E Z=0 and E[H Z]=∫ᵣ K dμ². Taking H=Z in the same identity gives E Z²=μ²(R), since the only surviving double difference there is the pair indicator and the reverse pair is excluded. All moments exist by a polynomial bound in the realized count. If K has fixed sign and magnitude at least b on R, Cauchy–Schwarz gives Var H ≥ b²μ²(R).

**Direct term.** Let X=y−x, with spatial direction e near axis 1. Pick x and y just inside the two opposite null boundaries near (1/2,−e/2) and (3/2,e/2). Require

$$
0<x^0+e\cdot\mathbf x<\epsilon,\qquad
0<2-y^0-e\cdot\mathbf y<\epsilon,
\qquad \lambda=N(\tau/2)^4\in I .
$$

Choose a compact positive interval I where the nonzero polynomial Σ Cₙwₙ λⁿ/n! has constant sign bounded away from zero. Such an I exists because all Cₙ>0. For the proposed stencil [1/2,7/10] works. These pairs have τ² of order N^(−1/2). For each sufficiently small **fixed** ε their measure μ² is at least a constant times N^(3/2). Indeed take the spatial radius near 1−ε/2, direction in a small open cap and x in a small open neighborhood of (1/2+ε/4,−(1/2−ε/4)e). At that radius in the null limit both gaps at the center of this neighborhood are ε/2. The allowed thickness in X⁰ at fixed radius is of order N^(−1/2). The pair term whose endpoints are exactly x,y has expectation

$$
\frac{\tau^2}{3}\left[(X^0)^2-X_2^2\right]e^{-\lambda}
\sum_n C_n w_n\lambda^n/n! .
$$

This follows by the same rest rotation, now without averaging the boost direction. Its absolute size is at least b₀ N^(−1/2) uniformly for small ε, since the boost is transverse to the probe.

**Longer intervals cannot cancel this on the chosen strip.** Every other contribution to the double difference has an interval containing both x and y, extending to the past of x or future of y or both. On either end write the future-directed extension vector as (h,u), with d=h−e·u≥0. The strip inequalities and the outer diamond require 2h−d≤ε. In coordinates h,d the transverse area element after integration is at most π(2hd−d²) ≤ 2πhd. For one or two extensions the full squared duration U is at least τ²+2|X_spatial|Σd, by the nonnegative Lorentz products of future-causal vectors. The squared flux of any one loop is ≤ const·U, by boosting its bounded rest area of order U with boost factor at most 2/√U. Only finitely many interior points can contribute to an interval for these weights. After marking any additional endpoint(s), the remaining count is Poisson of mean NU²/16. Thus every term in the four-term difference is bounded in expectation by

$$
C U\Pr[\operatorname{Pois}(NU^2/16)\le n_{\max}]
\le C' N^{-1/2} \exp[-c' N\sum d^2].
$$

The constants can be chosen independently of small ε. For each extra endpoint integrate against its intensity. The resulting factor is bounded by

$$
C''N\int_0^\infty d(\epsilon+d)^2\exp(-c'N d^2)\,\mathrm d d
=O(\epsilon^2+N^{-1}).
$$

First choose ε small, then N large. The absolute contribution of all extensions is less than half the direct lower bound. Applying the pair score proves the variance claim. This proof concerns the specific sum of local interval functionals. A cross-interval counterterm could violate its premises.

## Remaining smooth-field and physical tests

The [exploratory affine challenge](affine.md) asks whether the signed mean already fails on F₀₁=t−1. A triangle samples this linear field at its centroid. In the nearly null limit, relative to the endpoint midpoint each triangle centroid adds one third of the boosted middle displacement. For two unit-diamond displacements (x,a) and (y,b) centered at rest, the leading new transverse moment is proportional to the mean square of the transverse part of xa−yb+(aaᵀ−bbᵀ)e. Here e is the boost axis. The cross term vanishes under inversion. Rotational averaging and dividing by the usual transverse fraction 2/3 gives |xa−yb|²+[3 tr(M²)−tr(M)²]/10 for M=aaᵀ−bbᵀ. Apply the same pair and area factors as Cₙ. [The weighted sum of the resulting ratios](affine.log) is −.000044 ± .000341 on a paired batch jackknife. It does not resolve a new leading divergence. It supplies no locality proof.

Run `bash replay.sh` for seven Lean arithmetic identities, nine Z3 tests, symbolic tensor and angular identities, quadrature, affine and sample scoring. Add `--full` to regenerate the common samples and calibration. The variance proof and field-theoretic conditions are analytical arguments outside Lean. Coordinate duration and distances enter the external probes and the continuum Cₙ table. The test cannot distinguish inferred geometry from a fundamental metric with the same order statistics.
