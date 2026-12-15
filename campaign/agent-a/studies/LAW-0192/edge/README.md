# How much moving weight can escape a local detector?

**Certified finite comparison conditional on the disk inequalities.** Let μ be half the measured zero-momentum two-charge edge, M=2 asinh m the free line energy, and μ/M between ½ and 2. We do not assume equality. Use a spatial shell μ/2 ≤ |p| ≤ μ. Count the mean sum of pole residues Z with energies up to kμ, with the convention Z/(2E) for the transfer amplitude. We test the half-reference value 15 μ²/g². The final certified ceiling is at most .789 of this target even for k=2.25 across all 16 rows. The result applies to the normalized local bilinear and any relative-coordinate Wilson-string superposition with unit sum of absolute coefficients. It does not assume a fit to the pole shape. μ itself has not been measured in the disk theory.

[Before scores](plan.md) · [Radial extension](tighten.md) · [Variance extension](variance.md) · [All comparisons](verify.log) · [Proposed lags](data.csv) · [Lean](Edge.lean) · [SMT](smt.py)

## Conditions

Use [LAW-0191](../../LAW-0191/proof.md) with two flavors, full disk λ=1, replica count N, compact links, zero exterior, stationary translation-invariant positive-transfer limit and no flavor breaking. Keep 1/g≥B₀. All bounds are uniform in the positive gauge marginal. Write A,D for the flat massive and massless inverse kernels, F=(A*D)(0), B₀=(A*A)(0), v=m²F. Write Aₜ,Dₜ for their values at zero spatial displacement and time lag t. The measured threshold, energy, transfer, spatial momentum and equal lapse are external to this test. It does not establish emergent time or length. A background metric producing the same records remains possible.

## An all-lag bound

Let pⱼ(t) be the probability of displacement t in j steps of the one-axis (1,4,1)/6 walk. The central probabilities obey pⱼ(0)² ≤ 1/(2j) for j≥1. Check j=1,2 directly. For rⱼ=pⱼ₊₁(0)/pⱼ(0), r₂=22/27 and

$$
 r_{j+1}=\frac{4j+6-(j+1)/r_j}{3j+6},\qquad
 U_j=\frac{8j^2+4j}{8j^2+8j+1}.
$$

The increasing map sends Uⱼ below Uⱼ₊₁ and Uⱼ²≤j/(j+1). Z3 checks these rational identities and Lean proves the cleared product induction step. For t>0, Dₜ=(2/3) Σ pⱼ(t)pⱼ(0)³. Insert the bound and the Laplace representation of j^(-3/2). The generating function at e^(-u), obtained from the decaying solution of the one-axis resolvent, is 3 exp(u−tE)/sinh E with cosh E=3 exp(u)−2. Changing variables cancels the prefactor against du/dE. Therefore

$$
 D_t\le\frac{2}{3\,2^{3/2}\Gamma(3/2)}
 \int_0^\infty \sqrt{\log[(2+\cosh E)/3]}\,e^{-tE}\,dE
 \le\frac1{\sqrt{27\pi}\ t^2}.
$$

Indeed (2+cosh E)/3 ≤ exp(E²/6) by comparing coefficients, starting with the equal quadratic terms. Nonnegative summands justify the exchanges. This argument uses the product walk in four dimensions.

## The string and covariance bounds

At fixed time join flavor 1 at x to flavor 2 at x+r by any fixed spatial unitary Wilson string. Sum these observables with deterministic weights f(r), normalized by √N as before. Strings disappear in absolute-value bounds at fixed links. The two-line Wick term has bound Dₜ² for any pair of endpoint choices. One may instead use Aₜ² + a m²(3D₀+2Nv)Dₜ² with the radial factor a below. Expand the first diagonal line once as in LAW-0191. Differentiating its opposite-flavor successor costs D₀, the determinant costs Nv. When the derivative hits the second line, the two propagators split that line at z, with product at most D₀ times the massless second line by the hitting inequality. Repeat on the unexpanded term of the second line. Durations t are common even for different spatial endpoints.

For a normalized disk radius squared x, the conditional integration-by-parts coefficient divided by m⁴ is at most

$$
 a_N=\int_0^1(1-s)^N e^{Ns}\,ds.
$$

Indeed p(x+s)/p(x) ≤ (1−s)^N exp(Ns) by dropping the nonpositive contact exponent and using (1−x−s)/(1−x)≤1−s. The determinant derivative is retained separately. Use any upper bound a on this integral, including one in the primary test. Define Q(x,x′)=G₁₂(x,x′) for same-time endpoints. Suppose its conditional RMS is at most q. Initially q=v by the flavor-switch expansion.

For the collective term N⟨Q(x,x′) Q(y,y′)*⟩ the bound at t>0 with h=ceil(t/2) is

$$
 N a m^4 \left[D_0(F-B_0)q + NFq^2 + 4F D_h^2 + Fv^2\right].
$$

To see this expand the first Q once as Pᵤ σ G₂₂ and integrate by parts. Differentiating G₂₂ gives the kernel A(x,z)D₀(D−A)(z,x′), summing to at most D₀(F−B₀) by nonnegative Fourier transform. Bound the spectator in mean absolute value by q. The determinant derivative brings Q(z,z) and the spectator together, costing q² by Cauchy, with Σ A(x,z)D(z,x′)≤F. Hitting the spectator gives D(y,z)D(z,y′). Average the two squares, then use D²≤2AD+v². Each convolution of A(x,z)D(z,x′) with a pointwise AD product costs at most 2F Dₕ² because one factor has lag at least h. This also proves the claimed bound for the local source.

At equal time use D₀² directly on the spectator derivative. This first pass with q=v gives the uniform improvement

$$
 q^2\le\min\{v^2, a m^4[D_0(F-B_0)v+NFv^2+FD_0^2]\}
$$

for the least RMS bound. Use an upper enclosure for that new q in the preceding inequality. The pointwise v² in the spectator estimate stays unchanged. These estimates do not factorize the conditional matter state.

## Decision for the dressed shell

Combine the two-line and collective ceilings into H(t). For f with sum of absolute coefficients one the same H(t) holds by triangle inequality on the double sum. Positive transfer gives the following necessary inequality for mean Z over the shell, counting zero where no state qualifies.

$$
 \frac{\text{mean }Z}{15\mu^2/g^2}\le
 \frac{12\pi^2 k}{(7/8)15B_0^2}\frac{H(t)\exp(k\mu t)}{\mu^4}.
$$

Each qualifying branch contributes at least Z exp(−kμt)/(2kμ), integrated over normalized momentum volume (7/8)μ³/(6π²). The spectral argument would fail with signed weights. The local operator is included as f concentrated at zero. The ceiling also covers a sum of spectral weights in the same normalization.

| k | Primary exclusions / 16 | Radial and coarse-line exclusions / 16 | Variance extension / 16 | Final worst ratio, rounded up |
|---:|---:|---:|---:|---:|
|1.9|12|16|16|.429|
|2|11|16|16|.494|
|2.25|8|12|16|.789|

A row passes only if every allowed μ/M is covered. These are sufficient exclusions, so a miss means unresolved. The last two columns of tests were designed after seeing earlier results. They add no fitted constants. A relativistic edge √(4μ²+p²) would fall entirely in the last window. That dispersion is a conditional comparison. If the observed moving edge exceeds 2.25μ the test cannot cover the entire subthreshold region. A tiny atom remains possible. All 16 cases use d=1/m in {10,20,40,80} and N in {1,2,4,8}. The improved massive-line estimate was used only at d=10 in the radial test and at d=10,20 in the variance test, which explains the nonmonotone ceilings.

## Independent arithmetic and replay

[Generator](build.py) proposes lags using floating search on 150 contiguous ratio intervals per cut and row. [Verifier](verify.py) reads only those lags and conservative constants. It verifies D₀,F,B₀ from scratch with directed ratio updates on 100,000 terms and scale 10⁴⁰, independently of the generator's positive two-sequence recurrence. The central probability to the fourth power has tail ≤1/(4J) after J by the new inequality. Use coefficients 2/3 for D₀ and (2/3)q₀^(j+1) for A at step j, q₀=3d²/(3d²+2). Compute F=d²(D₀−A₀), B₀=−∂A₀/∂(m²). Only a lower bound for B₀ is required. For the axial refinement [fine.py](fine.py) uses 60,000 terms and the recurrence

$$
 3[(j+1)^2-t^2]p_{j+1}(t)=2(j+1)(2j+1)p_j(t)-j(j+1)p_{j-1}(t)
$$

from [the parent](../../LAW-0191/certificate.md), starting at pₜ(t)=6^(-t). The absolute Fourier bound pⱼ(t)≤pⱼ(0) gives the same tail. For the massive tail q₀^8000<10^(-5) for both refined d. The radial integral is bounded by integrating 49 exponential terms against the beta weight and summing a geometric majorant of the remaining terms.

For each interval enlarge M to [2m−m³/3,2m]. At fixed lag exp(kμt)/μ⁴ attains its maximum at an endpoint by log convexity. Use 3.14<π<22/7 and a Taylor upper bound with geometric remainder. The [log](verify.log) lists the 7,200-interval test for each method in groups of 150, with k multiplied by 20 and ratio bounds in thousandths. The final column is the first hundredth after the last failed interval or 50 for a complete pass. Lean and Z3 check polynomial implications, finite sums and the rival. The probabilistic inequalities, resolvent, limits and spectral interpretation are analytical inputs. Run **bash replay.sh** with Python 3.12, Lean 4.19 Std and z3-solver 4.15.4. A preliminary recurrence transcription was stopped and corrected before scoring. A first d=20 refinement omitted lag 34 and aborted. All 34 lags are now included.

## A surviving positive rival

Take a same-time relative cube of K nonzero displacements, for example side ceil(1/(αμ)) at supplied α. A uniform amplitude 1/K keeps the ceiling, but a normalized wavefunction 1/√K only gives KH(t). The distinction is physically material. In a positive diagonal transfer model give each single charge eigenvalue 3/4, the two-charge edge 9/16, and a normalized neutral vector uniform over the K displacements eigenvalue 3/5 or 9/16. Leave the local vector orthogonal to it and all other states identical. The local record is identical at every lag. For the first choice the hidden mode lies below 1.9μ with μ=log(4/3), by (3/5)^10>(3/4)^19. The wavefunction source sees unit overlap squared, the average sees 1/K. This is an exact positive-transfer counterexample to deducing extended-mode visibility from complete local records and a fixed edge alone. It is not a proposed realization of the disk action. Measuring string cross-correlations with independent normalization would distinguish the pair of models.
